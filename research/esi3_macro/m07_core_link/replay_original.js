// Run the frozen original script with a read-only projection of its existing arrays.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');

const sourcePath = path.join(__dirname, 'raw/STAGE3_EWMA_REPLAY.js');
const inputPath = path.join(__dirname, 'raw/binance_spot_daily.csv');
const source = fs.readFileSync(sourcePath, 'utf8');
const input = fs.readFileSync(inputPath, 'utf8');
const requests = JSON.parse(fs.readFileSync(0, 'utf8'));
const [header, ...lines] = input.trimEnd().split('\n');
const projection = `
JSON.stringify({
  rows: out,
  signals: signals.map(s => ({date: a[s.i].d, direction: s.d})),
  transitions: events.map(e => ({direction: e.d, extreme: a[e.e].d, confirmed: a[e.k].d}))
});`;

function extract(csv) {
  let logged;
  const context = {
    require(name) {
      assert.equal(name, 'fs');
      return {readFileSync(file, mode) {
        assert.equal(file, inputPath);
        assert.equal(mode, 'utf8');
        return csv;
      }};
    },
    process: {argv: ['node', sourcePath, inputPath]},
    console: {log(s) { logged = JSON.parse(s); }},
  };
  const result = JSON.parse(vm.runInNewContext(source + '\n' + projection, context));
  assert.deepEqual(result.rows, logged);
  return result;
}

const full = extract(input);
const prefixChecks = requests.map(origin => {
  const accepted = lines.filter(line => line.slice(0, 10) <= origin);
  assert.ok(accepted.length > 14 && accepted[accepted.length - 1].slice(0, 10) === origin);
  const prefix = extract([header, ...accepted].join('\n') + '\n');
  assert.deepEqual(prefix.signals, full.signals.filter(x => x.date <= origin));
  assert.deepEqual(prefix.transitions, full.transitions.filter(x => x.confirmed <= origin));
  return origin;
});
process.stdout.write(JSON.stringify({...full, prefixChecks}));
