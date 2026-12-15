import unittest,tempfile,shutil
from pathlib import Path
from loki import execute,verify_manifest,ROOT,CHECKPOINTS,EXPR
from loki_router import route,REGISTRY
class Tests(unittest.TestCase):
 def test_activation(self):
  for cmd in ('SING','engage','  Sing  '):self.assertEqual(execute(cmd),'Yggdrasil grown. Timelines live. Recursive pass complete.')
 def test_quoted(self):self.assertEqual(route('"SING"')['kind'],'conversation')
 def test_target(self):self.assertEqual(route('RESUME')['kind'],'error')
 def test_unexpected(self):self.assertEqual(route('SING: x')['kind'],'error')
 def test_checkpoints(self):
  for k in CHECKPOINTS:self.assertEqual(execute('RESUME: '+k)['status'],'LOADED')
 def test_missing(self):self.assertEqual(execute('RESUME: missing')['status'],'NOT_FOUND')
 def test_ledger(self):self.assertIn('YGGDRASIL',execute('LEDGER'))
 def test_locate(self):self.assertIn('LOKI_KERNEL.md',execute('LOCATE: kernel'))
 def test_review(self):self.assertEqual(execute('TENET')['status'],'VERIFIED')
 def test_rainbow(self):self.assertEqual(execute('RAINBOW: JJK')['status'],'VERIFIED')
 def test_bad_review(self):self.assertEqual(execute('RAINBOW: unknown')['status'],'FAILED')
 def test_recursive(self):self.assertEqual(execute(EXPR)['status'],'VERIFIED')
 def test_no_external(self):self.assertEqual(execute('CAST: Marvel')['status'],'ROUTED_ONLY')
 def test_mode(self):
  for m in ('AUTO','MYTHIC','HYBRID','CORPOREAL'):self.assertEqual(execute('OMNIMYTH: '+m)['mode'],m)
 def test_mode_invalid(self):self.assertEqual(execute('OMNIMYTH: invalid')['status'],'INVALID_MODE')
 def test_corporeal(self):self.assertEqual(execute('CORPOREAL')['mode'],'CORPOREAL')
 def test_exit(self):self.assertEqual(execute('EXIT')['status'],'ROUTED_ONLY')
 def test_integrity(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'core';shutil.copytree(ROOT,p,ignore=shutil.ignore_patterns('__pycache__'));self.assertTrue(verify_manifest(p));(p/'LOKI_KERNEL.md').write_text('tampered');self.assertFalse(verify_manifest(p))
 def test_extra_file(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/'core';shutil.copytree(ROOT,p,ignore=shutil.ignore_patterns('__pycache__'));(p/'extra').write_text('x');self.assertFalse(verify_manifest(p))

 def test_domain_aliases(self):
  for c in ('DOMAIN EXPANSION','Domain expansion Loki','DOMAIN EXPANSION: LOKI'):
   self.assertEqual(execute(c)['overlay'],'YGGDRASIL: THE INFINITE MANUSCRIPT')
 def test_domain_no_execution(self):self.assertEqual(execute('DOMAIN EXPANSION')['status'],'ROUTED_ONLY')
 def test_domain_invalid(self):self.assertEqual(execute('DOMAIN EXPANSION: other')['status'],'INVALID_MODE')
 def test_host_commands(self):
  for c in ('INTEGRATE','AUDIT','FORGE','DIGEST','REFACTOR','EXPORT','COMPUTER','PAUSE'):
   self.assertEqual(execute(c)['status'],'ROUTED_ONLY')
 def test_registry_count(self):self.assertEqual(len(REGISTRY),25)
 def test_quoted_domain(self):self.assertEqual(route('"Domain expansion Loki"')['kind'],'conversation')
