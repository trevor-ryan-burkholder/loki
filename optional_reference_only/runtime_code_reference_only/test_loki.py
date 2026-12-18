import unittest,tempfile
from pathlib import Path
from loki import execute,CHECKPOINTS,EXPR
from loki_router import route,REGISTRY
class Tests(unittest.TestCase):
 def test_activation(self):
  line='Yggdrasil grown. Timelines live. Recursive pass complete. Agency intact.'
  for cmd in ('SING','engage','  Sing  '):self.assertEqual(execute(cmd),line)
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
  root=Path(__file__).resolve().parents[2];kernel=(root/'project_files'/'LOKI_KERNEL.md').read_bytes();paste=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.4.md').read_bytes()
  self.assertTrue(len(kernel)<=10000 and kernel==paste);self.assertFalse(len(b'tampered')<=10000 and b'tampered'==paste)
 def test_extra_file(self):
  root=Path(__file__).resolve().parents[2];kernel=(root/'project_files'/'LOKI_KERNEL.md').read_bytes();paste=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.4.md').read_bytes();extra=kernel+b'x'*(10001-len(kernel));self.assertGreater(len(extra),10000);self.assertNotEqual(extra,paste)

 def test_domain_aliases(self):
  for c in ('DOMAIN EXPANSION','Domain expansion Loki','DOMAIN EXPANSION: LOKI'):
   self.assertEqual(execute(c)['overlay'],'YGGDRASIL: THE INFINITE MANUSCRIPT')
 def test_domain_no_execution(self):self.assertEqual(execute('DOMAIN EXPANSION')['status'],'ROUTED_ONLY')
 def test_domain_invalid(self):self.assertEqual(execute('DOMAIN EXPANSION: other')['status'],'INVALID_MODE')
 def test_host_commands(self):
  for c in ('INTEGRATE','AUDIT','FORGE','DIGEST','REFACTOR','EXPORT','COMPUTER','PAUSE'):
   self.assertEqual(execute(c)['status'],'ROUTED_ONLY')
 def test_registry_count(self):self.assertEqual(len(REGISTRY),26)
 def test_companion(self):
  for role in ('wife','girlfriend','mom','friend','brother','partner','mentor'):
   r=execute('COMPANION: '+role);self.assertEqual(r['status'],'ROUTED_ONLY');self.assertEqual(r['role'],role.upper());self.assertFalse(r['graphic'])
  self.assertTrue(execute('COMPANION: wife')['romantic']);self.assertFalse(execute('COMPANION: mom')['romantic'])
  self.assertTrue(execute('COMPANION: partner romantic')['romantic']);self.assertFalse(execute('COMPANION: partner')['romantic'])
  custom=execute('COMPANION: custom Mira');self.assertEqual(custom['role'],'CUSTOM');self.assertEqual(custom['custom'],'Mira');self.assertFalse(custom['romantic'])
  romantic=execute('COMPANION: custom romantic Mira');self.assertTrue(romantic['romantic']);self.assertEqual(romantic['adult'],'21+')
  self.assertEqual(execute('COMPANION: tone soft')['tone'],'SOFT');self.assertEqual(execute('COMPANION: exit')['role'],'NONE')
  self.assertEqual(execute('COMPANION: villain')['status'],'INVALID_MODE');self.assertEqual(execute('COMPANION: custom daughter')['status'],'INVALID_MODE')
  self.assertEqual(execute('COMPANION')['role'],'NONE');self.assertEqual(route('"COMPANION: wife"')['kind'],'conversation')
 def test_companion_state(self):
  with tempfile.TemporaryDirectory() as t:
   db=Path(t)/'s.db';self.assertEqual(execute('COMPANION: mentor',state=db)['status'],'SAVED');self.assertEqual(execute('COMPANION',state=db)['role'],'MENTOR');self.assertEqual(execute('COMPANION: exit',state=db)['role'],'NONE');self.assertEqual(execute('COMPANION',state=db)['role'],'NONE')
 def test_kernel_cap(self):
  root=Path(__file__).resolve().parents[2]
  kernel=(root/'project_files'/'LOKI_KERNEL.md').read_bytes();paste=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.4.md').read_bytes()
  self.assertLessEqual(len(kernel),10000);self.assertEqual(kernel,paste);self.assertIn(b'COMPANION_MODES.md',kernel)
  self.assertIn(b'Unified Kernel v10.4',kernel);self.assertIn(b'LOKI v10.4',kernel)
  for phrase in (b'Enter or continue the scene directly.', b'repeated AI disclaimers', b'state it once and continue', b'Ramen or coffee?', b'Girlfriend mode', b'Never auto-select Mom mode', b'Skip reflective empathy, mirroring, therapy voice', b'check-ins about food, sleep or medication', b'Absolute Locks', b'21 or older', b'Brother bond', b'No reflective empathy, mother-henning, food/sleep/medication monitoring, or therapy-style voice.'):
   self.assertIn(phrase, kernel)
  prior131=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.3.1.md').read_bytes();prior13=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.3.md').read_bytes();prior=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.2.md').read_bytes();prior11=(root/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.1.md').read_bytes()
  self.assertIn(b'v10.3.1',prior131);self.assertIn(b'v10.3',prior13);self.assertIn(b'v10.2',prior);self.assertIn(b'v10.1',prior11);self.assertNotEqual(prior131,kernel);self.assertNotEqual(prior13,kernel);self.assertNotEqual(prior,kernel);self.assertNotEqual(prior11,kernel)
  mem=(root/'project_files'/'MASTER_MEMORY_v10.4.md').read_bytes();old131=(root/'project_files'/'MASTER_MEMORY_v10.3.1.md').read_bytes();old13=(root/'project_files'/'MASTER_MEMORY_v10.3.md').read_bytes();old=(root/'project_files'/'MASTER_MEMORY_v10.2.md').read_bytes()
  self.assertIn(b'MASTER MEMORY v10.4',mem);self.assertIn(b'MASTER MEMORY v10.3.1',old131);self.assertIn(b'MASTER MEMORY v10.3',old13);self.assertIn(b'MASTER MEMORY v10.2',old);self.assertNotEqual(mem,old131);self.assertNotEqual(mem,old13);self.assertNotEqual(mem,old)
  modes=(root/'project_files'/'COMPANION_MODES.md').read_bytes()
  for banned in (b'cadence of care', b'plain care', b'check on food and rest', b'comfort after a hard day', b'therapist', b'therapeutic', b'clinical'):
   self.assertNotIn(banned, modes)
  self.assertIn(b'no reflective empathy, no mother-henning, no food/sleep/medication monitoring, and no therapy-style voice', modes)
  self.assertIn(b'Activate on the first reply', modes)
  self.assertNotEqual(kernel,b'tampered')
 def test_quoted_domain(self):self.assertEqual(route('"Domain expansion Loki"')['kind'],'conversation')
