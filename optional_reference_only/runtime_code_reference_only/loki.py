"""LOKI local CLI: explicit state and deterministic audit; host work stays routed."""
import argparse,json,re,sys,sqlite3
from pathlib import Path
from loki_router import route,REGISTRY
from yggdrasil import ROOT,BRANCHES,resolve,seed,Store
from audit import active_paths,verify_manifest,review
CHECKPOINTS={k:Path(v['source']).name for k,v in BRANCHES.items()}
EXPR='Loki{Loki++; Loki();}()[Loki]'
ROLES={'WIFE','GIRLFRIEND','MOM','FRIEND','BROTHER','PARTNER','MENTOR'}
ROMANTIC_ROLES={'WIFE','GIRLFRIEND'}
TONES={'WARM','PLAYFUL','STEADY','SOFT','DIRECT','MISCHIEVOUS'}
BANNED_ROLES={'MINOR','CHILD','KID','TEEN','UNDERAGE','SCHOOLGIRL','SCHOOLBOY','LOLITA','JAILBAIT','DAUGHTER','SON','INFANT','LOLI','PRETEEN','TWEEN'}

def _banned(text):
    return bool(set(re.findall(r'[A-Z0-9]+', text.upper())) & BANNED_ROLES)

def parse_companion(arg):
    raw=' '.join(arg.split())
    key=raw.upper()
    if _banned(key):
        return {'status':'INVALID_MODE','role':raw,'message':'Refused role'}
    if key in ('','STATUS'):
        return {'op':'status'}
    if key in ('EXIT','OFF'):
        return {'op':'exit'}
    if key.startswith('TONE '):
        tone=key.split(' ',1)[1].strip()
        if tone not in TONES:
            return {'status':'INVALID_MODE','tone':tone}
        return {'op':'tone','tone':tone}
    romantic=False
    custom=None
    if key.startswith('CUSTOM ROMANTIC '):
        parts=raw.split(None,2)
        custom=parts[2].strip() if len(parts)==3 else ''
        romantic=True
        role='CUSTOM'
    elif key.startswith('CUSTOM '):
        parts=raw.split(None,1)
        custom=parts[1].strip() if len(parts)==2 else ''
        role='CUSTOM'
    elif key=='PARTNER ROMANTIC':
        role='PARTNER'
        romantic=True
    elif key in ROLES:
        role=key
        romantic=role in ROMANTIC_ROLES
    else:
        return {'status':'INVALID_MODE','role':raw}
    if role=='CUSTOM' and (not custom or _banned(custom)):
        return {'status':'INVALID_MODE','role':'CUSTOM'}
    out={'op':'set','role':role,'romantic':romantic,'graphic':False}
    if romantic:
        out['adult']='21+'
        out['consent']='voluntary-revocable'
    if custom:
        out['custom']=custom
    return out

def execute(text,*,state=None,checkpoint_json=None,private=None):
    if text.strip()==EXPR:return review(private=private)
    r=route(text)
    if r['kind']!='route':return r
    cmd,arg=r['command'],r['target'];key=arg.upper();branch=resolve(arg) if arg else None
    if cmd=='SING':return r['response']
    if cmd in ('TENET','RAINBOW'):return review(arg,private)
    if cmd=='LOCATE':
        hits=[]
        for root in (ROOT, ROOT.parent/'project_files'):
            if root.is_dir():hits.extend(p for p in active_paths(root) if arg.casefold() in p.casefold())
        return sorted(set(hits))
    if cmd=='LEDGER' and not arg:return (ROOT.parent/'project_files'/'CONTINUITY_INDEX.md').read_text()
    if cmd in ('RESUME','LEDGER','SAVE') and not branch:return {'status':'NOT_FOUND','checkpoint':arg}
    if cmd=='UNDO' and arg and not branch:return {'status':'NOT_FOUND','checkpoint':arg}
    if cmd in ('SAVE','UNDO') and not state:return {'status':'STATE_REQUIRED','message':'Supply --state outside the core directory'}
    if cmd=='SAVE' and not checkpoint_json:return {'status':'INVALID_COMMAND','message':'Supply --checkpoint-json'}
    if cmd=='DOMAIN EXPANSION' and key not in ('','LOKI'):return {'status':'INVALID_MODE','target':arg}
    if cmd in ('OMNIMYTH','CORPOREAL'):
        mode='CORPOREAL' if cmd=='CORPOREAL' else key
        if mode and mode not in ('AUTO','MYTHIC','HYBRID','CORPOREAL'):return {'status':'INVALID_MODE','mode':mode}
    if cmd not in ('RESUME','LEDGER','SAVE','UNDO','DOMAIN EXPANSION','OMNIMYTH','CORPOREAL','EXIT','PAUSE','COMPUTER','COMPANION'):return {'status':'ROUTED_ONLY',**r}
    store=None
    try:
        if state:store=Store(state)
        if cmd=='COMPANION':
            parsed=parse_companion(arg)
            if parsed.get('status')=='INVALID_MODE':return parsed
            op=parsed['op']
            if op=='status':
                role=store.get('companion_role') if store else None
                tone=store.get('companion_tone') if store else None
                return {'status':'LOADED' if store else 'ROUTED_ONLY','role':role or 'NONE','tone':tone or 'NONE','romantic':bool(store.get('companion_romantic')) if store else False,'graphic':False}
            if op=='exit':
                if store:
                    store.put('companion_role',None);store.put('companion_custom',None);store.put('companion_romantic',False)
                return {'status':'SAVED' if store else 'ROUTED_ONLY','role':'NONE','graphic':False}
            if op=='tone':
                if store:store.put('companion_tone',parsed['tone'])
                return {'status':'SAVED' if store else 'ROUTED_ONLY','tone':parsed['tone']}
            if store:
                store.put('companion_role',parsed['role']);store.put('companion_romantic',parsed['romantic'])
                if 'custom' in parsed:store.put('companion_custom',parsed['custom'])
            parsed.pop('op',None);parsed['status']='SAVED' if store else 'ROUTED_ONLY'
            return parsed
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
