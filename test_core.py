# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_word(self):
        self.assertEqual(run(E)["words"][0]["text"],"Example")
    def test_box(self):
        self.assertEqual(run(E)["words"][0]["width"],50)
    def test_conf(self):
        self.assertEqual(run(E)["words"][0]["confidence"],95.5)
    def test_lang(self):
        self.assertRaises(ValueError,run,dict(E,languages=["--bad"]))
    def test_bad_tsv(self):
        self.assertRaises(ValueError,run,dict(E,tsv="bad"))
    def test_adapter(self):
        from core import live
        with tempfile.TemporaryDirectory() as td:
            p=Path(td);exe=p/"tesseract";exe.touch();im=p/"demo.png";im.touch()
            with patch("core.subprocess.run",return_value=MagicMock(stdout=E["tsv"].encode())) as q:self.assertEqual(live(E,exe,im)["count"],1);self.assertIn("eng+ben",q.call_args.args[0])
