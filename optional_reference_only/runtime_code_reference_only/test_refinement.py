import json,unittest,tempfile,subprocess,sys,sqlite3
from pathlib import Path
RUNTIME=str(Path(__file__).resolve().parent/'loki.py')
from loki import execute,ROOT
from loki_router import route
from yggdrasil import BRANCHES,seed,resolve,Store
from audit import review,assets_check
class Refinement(unittest.TestCase):
 def test_all(self):
  r=review('ALL');self.assertEqual(r['status'],'INCOMPLETE');self.assertEqual(r['coverage']['private']['status'],'NOT_SUPPLIED');self.assertEqual(len(r['coverage']['asset_pairs']),5)
 def test_core_scope(self):self.assertEqual(review('CORE')['status'],'VERIFIED')
 def test_assets_scope(self):self.assertEqual(review('ASSETS')['status'],'VERIFIED')
 def test_private_required(self):self.assertEqual(review('PRIVATE')['status'],'FAILED')
 def test_private_bad(self):self.assertEqual(review('PRIVATE','/missing.zip')['status'],'FAILED')
 def test_empty_delimiter(self):
  for c in ('SING:','ENGAGE:','RESUME:','RAINBOW:','DOMAIN EXPANSION:'):self.assertEqual(route(c)['kind'],'error')
 def test_all_aliases(self):
  for k,m in BRANCHES.items():
   for alias in [k,*m['aliases']]:self.assertEqual(execute('RESUME: '+alias)['checkpoint'],k)
 def test_cli_errors(self):
  for c in ('RESUME','SING:','UNKNOWN COMMAND','RAINBOW: unknown','UNDO'):
   p=subprocess.run([sys.executable,RUNTIME,c],capture_output=True,text=True);self.assertNotEqual(p.returncode,0,c)
 def test_cli_activation(self):
  p=subprocess.run([sys.executable,RUNTIME,'engage'],capture_output=True,text=True);self.assertEqual(p.returncode,0);self.assertEqual(p.stdout.strip(),'Yggdrasil grown. Timelines live. Recursive pass complete. Agency intact.')
 def test_state_required(self):self.assertEqual(execute('SAVE: JJK')['status'],'STATE_REQUIRED')
 def test_state_inside_core(self):self.assertEqual(execute('RESUME: JJK',state=ROOT/'state.db')['status'],'FAILED')
 def test_persistence_and_undo(self):
  with tempfile.TemporaryDirectory() as t:
   db=Path(t)/'state.sqlite';f=Path(t)/'checkpoint.json';k=resolve('JJK');d=seed(k);orig=d['pending_player_choice'];d['pending_player_choice']='Operator-provided test choice';f.write_text(json.dumps(d));self.assertEqual(execute('SAVE: JJK',state=db,checkpoint_json=f)['status'],'SAVED');self.assertEqual(execute('LEDGER: JJK',state=db)['state']['pending_player_choice'],d['pending_player_choice']);self.assertEqual(execute('UNDO',state=db)['status'],'ROLLED_BACK');self.assertEqual(execute('RESUME: JJK',state=db)['state']['pending_player_choice'],orig)
   with sqlite3.connect(db) as con:self.assertEqual(con.execute('SELECT count(*) FROM revisions').fetchone()[0],2)
 def test_invalid_save_no_mutation(self):
  with tempfile.TemporaryDirectory() as t:
   db=Path(t)/'s.db';f=Path(t)/'c.json';d=seed(resolve('JJK'));d['characters']='invalid';f.write_text(json.dumps(d));self.assertEqual(execute('SAVE: JJK',state=db,checkpoint_json=f)['status'],'FAILED');self.assertEqual(execute('RESUME: JJK',state=db)['state'],seed(resolve('JJK')))
 def test_branch_overlay(self):
  self.assertTrue(seed('JJK-MAKI-TRAINING')['overlays']['mirror_spectrum']);self.assertIsNone(seed(resolve('JJK'))['overlays']['mirror_spectrum'])
 def test_mode_persistence(self):
  with tempfile.TemporaryDirectory() as t:
   db=Path(t)/'s.db';self.assertEqual(execute('OMNIMYTH: HYBRID',state=db)['status'],'SAVED');self.assertEqual(execute('OMNIMYTH',state=db)['mode'],'HYBRID');self.assertEqual(execute('DOMAIN EXPANSION LOKI',state=db)['status'],'SAVED');self.assertEqual(execute('EXIT',state=db)['status'],'SAVED');s=Store(db);self.assertFalse(s.get('domain_overlay'));s.close()
 def test_no_cross_branch(self):
  with tempfile.TemporaryDirectory() as t:
   db=Path(t)/'s.db';f=Path(t)/'c.json';f.write_text(json.dumps(seed('MIRROR-EARTH')));self.assertEqual(execute('SAVE: JJK',state=db,checkpoint_json=f)['status'],'FAILED')
 def test_no_undo_seed(self):
  with tempfile.TemporaryDirectory() as t:self.assertEqual(execute('UNDO: JJK',state=Path(t)/'s.db')['status'],'FAILED')
