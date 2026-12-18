import unittest, subprocess, sys
from pathlib import Path
from loki import execute
from loki_router import route
class RecursivePass(unittest.TestCase):
    def test_exact_operator_phrase(self):
        for phrase in ('Loki on all files','LOKI ALL','LOKI: ALL','LOKI: ALL FILES','  loki   on all files  '):
            r=route(phrase); self.assertEqual((r['command'],r['target']),('RAINBOW','ALL'))
    def test_bare_overlay_unchanged(self):
        self.assertEqual(route('LOKI')['command'],'LOKI')
    def test_quoted_phrase_is_data(self):
        self.assertEqual(route('"Loki on all files"')['kind'],'conversation')
    def test_missing_private_is_incomplete(self):
        self.assertEqual(execute('Loki on all files')['status'],'INCOMPLETE')
    def test_incomplete_exit_nonzero(self):
        p=subprocess.run([sys.executable,str(Path(__file__).resolve().parent/'loki.py'),'Loki on all files'],capture_output=True,text=True)
        self.assertNotEqual(p.returncode,0)
    def test_bad_private_fails(self):
        self.assertEqual(execute('Loki on all files',private='/missing.zip')['status'],'FAILED')
