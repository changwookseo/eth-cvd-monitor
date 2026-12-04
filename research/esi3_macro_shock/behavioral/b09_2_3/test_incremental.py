import json
import unittest

from incremental import CHECK, HERE, SEED, chunks, merge, repair, scan


class IncrementalTest(unittest.TestCase):
    def test_gaps_and_repeat(self):
        rows={1:(1,),3:(3,),5:(5,)}
        calls=[]
        def fetch(a,b):
            calls.append((a,b))
            return {i:(i,) for i in range(a,b)},{}
        def accept(raw,receipt,a,b):
            return raw
        self.assertEqual(chunks(rows,1,6),[(2,3),(4,5)])
        self.assertEqual(repair(rows,1,6,fetch,accept),([(2,3),(4,5)],[]))
        self.assertEqual(repair(rows,1,6,fetch,accept),([],[]))
        self.assertEqual(calls,[(2,3),(4,5)])

    def test_failed_range_and_conflicts(self):
        rows={5:(2,)}
        self.assertEqual(repair(rows,4,6,lambda a,b:(None,{}),lambda *args:None),([(4,5)],[(4,5)]))
        with self.assertRaisesRegex(ValueError,"conflicting"):
            merge(rows,{4:(1,),5:(3,)})
        self.assertNotIn(4,rows)

    def test_saved_gzip_sha_and_actual_asof(self):
        live=json.loads((HERE/"LATEST_OBSERVATION.json").read_bytes())
        end=int(CHECK.OBSERVER.parse(live["cutoff"]).timestamp())//60
        rows,receipts=scan(SEED,HERE/"store",CHECK.OBSERVER.parse(live["as_of"]),end-480,end)
        self.assertEqual(len(receipts),3)
        self.assertEqual(chunks(rows,end-480,end),[])
        first=json.loads((HERE/"LIVE_EXECUTION.json").read_bytes())
        rows,_=scan(SEED,HERE/"store",CHECK.OBSERVER.parse(first["as_of"]),end-480,end)
        self.assertEqual(chunks(rows,end-480,end),[(end-5,end)])


if __name__=="__main__":
    unittest.main()
