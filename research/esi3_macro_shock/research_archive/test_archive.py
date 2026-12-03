"""Test the new archive only; prior research is never executed."""
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import archive


class CatalogChecks(unittest.TestCase):
    def test_calls_resolve(self):
        self.assertEqual(len(archive.DISPATCH),7)
        for name in archive.DISPATCH.values():
            self.assertTrue((archive.HERE/name).is_file())

    def test_missing_new_study_is_reported(self):
        listed = archive.listed

        def add_unknown(commit,scope):
            rows = listed(commit,scope)
            if commit=="HEAD" and scope==archive.SHOCK:
                rows[scope+"/unregistered/evidence.json"] = {"blob":"0"*40,"mode":"100644"}
            return rows

        with patch.object(archive,"listed",side_effect=add_unknown):
            with self.assertRaisesRegex(ValueError,"unregistered source paths"):
                archive.validate(deep=False)

    def test_deleted_source_is_reported(self):
        listed = archive.listed

        def remove_source(commit,scope):
            rows = listed(commit,scope)
            if commit=="HEAD" and scope==archive.SHOCK:
                del rows[scope+"/S00_RESEARCH_CANONICAL.md"]
            return rows

        with patch.object(archive,"listed",side_effect=remove_source):
            with self.assertRaisesRegex(ValueError,"previous SHOCK source deleted"):
                archive.validate(deep=False)

    def test_register_appends_without_mutating_previous_records(self):
        initial = archive.HERE
        scope = archive.SHOCK+"/s07_8_5"
        h = {"parents":["S07-8-5"],"purpose":"fixture","hypothesis":"fixture","status":"fixture","resume":"fixture"}
        f = {"availability":"available","variables_and_parameters":"fixture"}
        r = {"status":"fixture","summary":"fixture","decision":"fixture","exclusion_or_limit":"fixture","resume":"fixture"}
        bundle = {"study_id":"TEST-APPEND", "commit":archive.SNAPSHOTS["SHOCK"]["commit"], "scope":scope,
                  "hypothesis":h,"formula":f,"result":r,
                  "evidence":{role:[] for role in archive.ROLES}}
        bundle["evidence"]["checkpoint"] = [scope+"/CHECKPOINT.json"]
        bundle["evidence"]["results"] = [scope+"/results.json"]
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory)
            names = (*archive.REGISTRIES,"SOURCE_RECEIPTS.json","DECISION_HISTORY.md",
                     "TREE_INVENTORY.json.gz","MACRO_HISTORY.txt.gz","SHOCK_HISTORY.txt.gz",archive.DELTA_BUNDLE)
            for name in names:
                shutil.copy(initial/name,target/name)
            descriptor = target/"descriptor.json"
            descriptor.write_text(json.dumps(bundle))
            with patch.object(archive,"HERE",target), redirect_stdout(io.StringIO()):
                archive.register(descriptor)
                archive.register(descriptor)
                archive.validate(deep=False)
                for name in archive.REGISTRIES:
                    old,new = archive.read(initial/name),archive.read(target/name)
                    self.assertEqual(old,new[:-2])
                    self.assertEqual([row["revision"] for row in new[-2:]],[1,2])
                self.assertTrue((target/"DECISION_HISTORY.md").read_text().startswith(
                                (initial/"DECISION_HISTORY.md").read_text()))


if __name__=="__main__":
    unittest.main()
