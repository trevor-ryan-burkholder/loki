"""Parse exact standalone commands; never execute historical source text."""
import json
from pathlib import Path
REGISTRY=json.loads(Path(__file__).with_name('commands.json').read_text())['commands']

def route(text):
    value=text.strip()
    normalized=' '.join(value.upper().split())
    if normalized in ('LOKI ON ALL FILES','LOKI ALL','LOKI: ALL','LOKI: ALL FILES'):
        value='RAINBOW: ALL'
    if normalized=='DOMAIN EXPANSION LOKI':
        value='DOMAIN EXPANSION: LOKI'
    head,sep,tail=value.partition(':')
    name=' '.join(head.upper().split())
    if name not in REGISTRY:
        return {'kind':'conversation','text':text}
    cmd=REGISTRY[name].get('alias',name)
    spec=REGISTRY[cmd];arg=tail.strip()
    error=None
    if sep and not arg:error='Empty target delimiter'
    elif spec['argument']=='required' and not arg:error='Target required'
    elif spec['argument']=='none' and sep:error='Unexpected target'
    if error:return {'kind':'error','status':'INVALID_COMMAND','command':cmd,'message':error}
    result={'kind':'route','command':cmd,'handler':spec['handler'],'target':arg}
    if 'response' in spec:result['response']=spec['response']
    return result
