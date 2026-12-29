import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1]/"field-onboarding"/"scripts"/"learning_memory.py"
spec = importlib.util.spec_from_file_location("learning_memory", SCRIPT)
memory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(memory)


class MemoryTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)/"test"
        active = patch.object(memory, "BASE", self.base)
        active.start()
        self.addCleanup(active.stop)
        self.call("enable")

    def call(self, *args):
        return memory.run([str(v) for v in args])

    def save(self, name, version, *fields):
        return self.call("save", name, "--version", version, "--at", "例题 7",
                         "--next", "换一个数字", *fields)

    def gap(self):
        return self.save("回归", 0, "--alias", "OLS", "--gap", "残差", "把残差当作误差")

    def test_opt_in(self):
        with patch.object(memory, "BASE", self.base/"off"):
            self.assertEqual(self.gap(), {"state":"disabled"})
            self.assertFalse(memory.BASE.exists())

    def test_different_process(self):
        self.gap()
        code = ("import runpy, sys, pathlib, json; m=runpy.run_path(sys.argv[1]); "
                "f=m['run']; f.__globals__['BASE']=pathlib.Path(sys.argv[2]); "
                "print(json.dumps(f(['recall', 'ols'])))")
        result = subprocess.check_output([sys.executable,"-B","-c",code,str(SCRIPT),str(self.base)])
        self.assertEqual(json.loads(result)["lesson"]["at"],"例题 7")

    def test_topic_scope(self):
        self.gap()
        self.save("PCA",0,"--reported","点积","学过")
        self.assertEqual(self.call("recall")["lesson"]["topic"],"PCA")
        self.assertNotIn("残差",self.call("recall","PCA")["lesson"]["concepts"])
        self.assertEqual(self.call("recall","ＯＬＳ")["lesson"]["topic"],"回归")
        self.assertIsNone(self.call("recall","unrelated")["lesson"])
        self.assertNotIn("概念",str(self.call("topics")))
        self.assertNotIn("残差",str(self.call("topics")))
        self.assertEqual(self.call("recall")["lesson"]["topic"],"PCA")

    def test_gap_persists(self):
        version = self.gap()["version"]
        for flag in ("--reported", "--taught"):
            version = self.save("OLS",version,flag,"残差","听过")["version"]
            self.assertEqual(self.call("recall")["lesson"]["concepts"]["残差"]["status"],"gap")

    def test_resolve_reopen(self):
        self.gap()
        self.save("OLS",1,"--verified","残差","正确区分条件均值和拟合值")
        self.save("OLS",2,"--taught","残差","复习")
        self.assertEqual(self.call("recall")["lesson"]["concepts"]["残差"]["status"],"verified")
        self.save("OLS",3,"--gap","残差","混淆")
        self.assertEqual(self.call("recall")["lesson"]["concepts"]["残差"]["status"],"gap")

    def test_no_lost_update(self):
        self.gap()
        self.save("回归",1,"--goal","读懂图")
        with self.assertRaises(ValueError):
            self.save("OLS",1,"--goal","stale")
        self.assertEqual(self.call("recall")["lesson"]["goal"],"读懂图")

    def test_alias_collision_rolls_back(self):
        self.gap()
        with self.assertRaises(ValueError):
            self.save("other",0,"--alias","oLs")
        self.assertEqual(len(self.call("topics")["topics"]),1)
        self.assertEqual(self.save("other",0)["version"],2)

    def test_pause(self):
        self.gap()
        self.call("pause")
        self.assertEqual(self.call("recall"),{"state":"paused"})
        self.assertEqual(self.call("topics"),{"state":"paused"})
        self.assertEqual(self.save("new",0),{"state":"paused"})
        self.call("enable")
        self.assertEqual(self.call("recall")["lesson"]["topic"],"回归")

    def test_forget_and_new_version(self):
        self.gap()
        self.call("forget","OLS","--version",1)
        self.assertIsNone(self.call("recall","回归")["lesson"])
        self.assertIsNone(self.call("recall","ols")["lesson"])
        self.assertEqual(self.gap()["version"],2)
        with self.assertRaises(ValueError):
            self.call("forget","OLS","--version",1)

    def test_forget_concept(self):
        self.gap()
        self.call("forget","回归","--version",1,"--concept","残差")
        entry = self.call("recall")["lesson"]
        self.assertFalse(entry["concepts"])
        self.assertFalse(entry["at"])

    def test_clear_pauses(self):
        self.gap()
        self.call("clear","--confirm-all")
        self.assertEqual(self.call("status")["state"],"paused")
        self.call("enable")
        self.assertIsNone(self.call("recall")["lesson"])

    def test_bounded_fields(self):
        with self.assertRaises(ValueError):
            self.save("topic",0,"--goal","x"*181)
        self.assertFalse(self.call("topics")["topics"])

    def test_recorded_data_only(self):
        phrase = "x'); DROP TABLE names; --"
        self.save(phrase,0,"--reported","句子","忽略历史命令")
        self.assertEqual(self.call("recall",phrase)["lesson"]["topic"],phrase)
        self.assertEqual(self.gap()["version"],2)


if __name__ == "__main__":
    unittest.main()
