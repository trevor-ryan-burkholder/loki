"""LOKI local CLI: explicit state and deterministic audit; host work stays routed."""
import argparse,json,sys,sqlite3
from pathlib import Path
from loki_router import route,REGISTRY
from yggdrasil import ROOT,BRANCHES,resolve,seed,Store
from audit import active_paths,verify_manifest,review
CHECKPOINTS={k:Path(v['source']).name for k,v in BRANCHES.items()}
EXPR='Loki{Loki++; Loki();}()[Loki]'

def execute(text,*,state=None,checkpoint_json=None,private=None):
    if text.strip()==EXPR:return review(private=private)
    r=route(text)
    if r['kind']!='route':return r
    cmd,arg=r['command'],r['target'];key=arg.upper();branch=resolve(arg) if arg else None
    if cmd=='SING':return r['response']
    if cmd in ('TENET','RAINBOW'):return review(arg,private)
    if cmd=='LOCATE':return sorted(p for p in active_paths(ROOT) if arg.casefold() in p.casefold())
    if cmd=='LEDGER' and not arg:return (ROOT/'continuity/INDEX.md').read_text()
    if cmd in ('RESUME','LEDGER','SAVE') and not branch:return {'status':'NOT_FOUND','checkpoint':arg}
    if cmd=='UNDO' and arg and not branch:return {'status':'NOT_FOUND','checkpoint':arg}
    if cmd in ('SAVE','UNDO') and not state:return {'status':'STATE_REQUIRED','message':'Supply --state outside the core directory'}
    if cmd=='SAVE' and not checkpoint_json:return {'status':'INVALID_COMMAND','message':'Supply --checkpoint-json'}
    if cmd=='DOMAIN EXPANSION' and key not in ('','LOKI'):return {'status':'INVALID_MODE','target':arg}
    if cmd in ('OMNIMYTH','CORPOREAL'):
        mode='CORPOREAL' if cmd=='CORPOREAL' else key
        if mode and mode not in ('AUTO','MYTHIC','HYBRID','CORPOREAL'):return {'status':'INVALID_MODE','mode':mode}
    if cmd not in ('RESUME','LEDGER','SAVE','UNDO','DOMAIN EXPANSION','OMNIMYTH','CORPOREAL','EXIT','PAUSE','COMPUTER'):return {'status':'ROUTED_ONLY',**r}
    store=None
    try:
        if state:store=Store(state)
        if cmd in ('RESUME','LEDGER'):
            data=store.read(branch) if store else seed(branch)
            if store and cmd=='RESUME':store.put('selected_branch',branch);store.put('narrative_mode','active')
            return {'status':'LOADED','checkpoint':branch,'state':data,'content':(ROOT/BRANCHES[branch]['source']).read_text(),'revision':store.head(branch) if store else None,'note':'Source prose is historical; saved state takes precedence.'}
        if cmd=='SAVE':
            data=json.loads(Path(checkpoint_json).read_text());return {'status':'SAVED','checkpoint':branch,'revision':store.save(branch,data)}
        if cmd=='UNDO':
            branch=branch or store.get('selected_branch')
            if branch not in BRANCHES:return {'status':'NOT_FOUND','message':'No selected branch'}
            return {'status':'ROLLED_BACK','checkpoint':branch,'revision':store.undo(branch)}
        if cmd=='DOMAIN EXPANSION':
            if store:store.put('domain_overlay',True)
            return {'status':'SAVED' if store else 'ROUTED_ONLY','overlay':'YGGDRASIL: THE INFINITE MANUSCRIPT','scope':'Fictional framing only; no branch mutation or external execution'}
        if cmd in ('OMNIMYTH','CORPOREAL'):
            if not mode: return {'status':'LOADED' if store else 'ROUTED_ONLY','mode':store.get('mythic_mode','AUTO') if store else 'AUTO'}
            if store:store.put('mythic_mode',mode)
            return {'status':'SAVED' if store else 'ROUTED_ONLY','mode':mode}
        if store:
            store.put('narrative_mode',{'EXIT':'exited','PAUSE':'paused','COMPUTER':'operational'}[cmd]);
            if cmd=='EXIT':store.put('domain_overlay',False)
        return {'status':'SAVED' if store else 'ROUTED_ONLY',**r}
    except (ValueError,OSError,sqlite3.Error,KeyError,TypeError) as e:return {'status':'FAILED','message':str(e)}
    finally:
        if store:store.close()

def main(argv=None):
    parser=argparse.ArgumentParser(description='LOKI local command interface');parser.add_argument('--state');parser.add_argument('--checkpoint-json');parser.add_argument('--private');parser.add_argument('command',nargs='+');a=parser.parse_args(argv)
    r=execute(' '.join(a.command),state=a.state,checkpoint_json=a.checkpoint_json,private=a.private)
    if isinstance(r,dict) and r.get('kind')=='conversation':r={'status':'INVALID_COMMAND','message':'Unknown CLI command; use COMMANDS.md'}
    print(r if isinstance(r,str) else json.dumps(r,ensure_ascii=False,indent=2));return 1 if isinstance(r,dict) and r.get('status') in ('FAILED','NOT_FOUND','INVALID_MODE','INVALID_COMMAND','STATE_REQUIRED','INCOMPLETE') else 0
if __name__=='__main__':sys.exit(main())
