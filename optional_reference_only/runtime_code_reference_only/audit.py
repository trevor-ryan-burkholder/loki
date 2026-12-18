"""Deterministic package checks. Not a semantic, security, or rights certification."""
import hashlib,json,re,struct,zipfile,zlib,xml.etree.ElementTree as ET
from pathlib import Path,PurePosixPath
from yggdrasil import ROOT,BRANCHES,ALIASES,seed,validate,resolve
from loki_router import REGISTRY,route
PROJECT=ROOT.parent
KERNEL_LOCKS=('Nature Clause','Absolute Locks','21 or older','Brother bond','COMPANION_MODES.md','No explicit sexual content','Mischief yes, malice no','Unified Kernel v10.4','Enter or continue the scene directly','Never auto-select Mom mode','Skip reflective empathy, mirroring, therapy voice','No reflective empathy, mother-henning, food/sleep/medication monitoring, or therapy-style voice.')

def require(condition):
    if not condition:raise AssertionError("Integrity condition failed")

def sha(data):return hashlib.sha256(data).hexdigest()
def active_paths(root):
    return {p.relative_to(root).as_posix() for p in root.rglob('*') if (p.is_file() or p.is_symlink()) and '__pycache__' not in p.relative_to(root).parts and p.relative_to(root).as_posix()!='manifest.json'}
def verify_manifest(root=ROOT):
    try:
        d=json.loads((root/'manifest.json').read_text()); paths=active_paths(root)
        return isinstance(d,dict) and set(d)==paths and all(not (root/n).is_symlink() and sha((root/n).read_bytes())==h for n,h in d.items())
    except (OSError,ValueError,TypeError):return False

def registry_check():
    try:
        for n,c in REGISTRY.items():
            if 'alias' in c:
                require(c['alias'] in REGISTRY and 'alias' not in REGISTRY[c['alias']])
            else: require(c['argument'] in ('none','optional','required') and c['execution'] in ('local','host') and c['handler'])
            arg=': target' if c.get('argument')=='required' else ''
            require(route(n+arg)['kind']=='route')
        return True
    except (AssertionError,KeyError,TypeError):return False

def checkpoint_check(branch):
    try:
        meta=BRANCHES[branch]; validate(seed(branch),branch)
        return (ROOT/meta['source']).is_file() and all(resolve(n)==branch for n in [branch,*meta['aliases']])
    except (OSError,ValueError,KeyError,TypeError):return False

def assets_check():
    registry=json.loads((ROOT/'assets/registry.json').read_text()); results={}
    for item in registry:
        try:
            png=(ROOT/'assets'/item['png']).read_bytes();svg=(ROOT/'assets'/item['svg']).read_bytes();require(png[:8]==b'\x89PNG\r\n\x1a\n');pos=8;types=[]
            while pos<len(png):
                length=struct.unpack_from('>I',png,pos)[0];end=pos+12+length;require(end<=len(png));kind=png[pos+4:pos+8];data=png[pos+8:pos+8+length];require(zlib.crc32(kind+data)==struct.unpack_from('>I',png,end-4)[0]);types.append(kind);pos=end
                if kind==b'IEND':break
            require(pos==len(png) and types[0]==b'IHDR' and types[-1]==b'IEND' and b'IDAT' in types)
            require(list(struct.unpack_from('>II',png,16))==item['dimensions']);el=ET.fromstring(svg);require(el.tag.endswith('svg'));require(sha(png)==item['png_sha256'] and sha(svg)==item['svg_sha256']);results[item['id']]=True
        except (OSError,AssertionError,ValueError,ET.ParseError,struct.error,IndexError):results[item['id']]=False
    return results

def private_check(path):
    with zipfile.ZipFile(path) as z:
        names=z.namelist(); require(len(names)==len(set(names)));require(all(not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts and '\\' not in n for n in names))
        d=json.loads(z.read('LOKI_PRIVATE/inventory.json'));asset=json.loads(z.read('LOKI_PRIVATE/assets.json'));objects=d['objects'];records=d['records'];root_hashes={x['sha256'] for x in d['inputs']};ids=set(); objpaths=set()
        for h,o in objects.items():
            name='LOKI_PRIVATE/'+o['path'];b=z.read(name);require(len(b)==o['bytes'] and sha(b)==h);objpaths.add(name)
        require(objpaths=={n for n in names if n.startswith('LOKI_PRIVATE/objects/') and not n.endswith('/')})
        for r in records:
            o=objects[r['sha256']];require((o['path'],o['bytes'],o['kind'])==(r['object'],r['bytes'],r['kind']));loc={k:r[k] for k in ('root_sha256','member_chain')};require(loc['root_sha256'] in root_hashes);require(r['occurrence_id']==sha(json.dumps([r['source'],loc],sort_keys=True).encode()));require(r['occurrence_id'] not in ids);ids.add(r['occurrence_id'])
        require({r['occurrence_id'] for r in asset}=={r['occurrence_id'] for r in records if r['kind']=='asset'});require(all(r['sharing']=='private_only' and r['rights']=='unverified' for r in asset))
        for n in names:
            if n not in objpaths:z.read(n)
    return {'objects':len(objects),'occurrences':len(records),'assets':len(asset),'status':'VERIFIED'}

def kernel_check():
    try:
        kernel=(PROJECT/'project_files'/'LOKI_KERNEL.md').read_bytes()
        paste=(PROJECT/'paste_into_instructions'/'LOKI_Grok_Project_Instructions_v10.4.md').read_bytes()
        text=kernel.decode()
        return len(kernel)<=10000 and kernel==paste and all(phrase in text for phrase in KERNEL_LOCKS) and (PROJECT/'project_files'/'COMPANION_MODES.md').is_file()
    except (OSError,UnicodeError):
        return False

def review(target='',private=None):
    scope=target.strip().upper() or 'ALL';checks={};coverage={};branch=resolve(target) if target else None
    if scope not in ('ALL','CORE','ASSETS','PRIVATE') and not branch:return {'status':'FAILED','scope':target,'message':'Unknown audit scope or checkpoint'}
    if scope in ('ALL','CORE') or branch:
        paths=active_paths(ROOT);checks['kernel']=kernel_check();checks['command_registry']=registry_check();checks['command_documentation']=all(f'| {n} |' in (PROJECT/'project_files'/'COMMANDS.md').read_text() for n in REGISTRY);checks['modules']=len([p for p in (PROJECT/'project_files').glob('[0-9][0-9]-*.md') if not p.name.endswith('-RESEARCH.md')])==25;checks['private_paths_absent']=not any(p.split('/')[0] in ('memory','objects','LOKI_PRIVATE') for p in paths);checks['checkpoints']=all(checkpoint_check(k) for k in ([branch] if branch else BRANCHES));checks['no_known_padding']=not any('loki_bulk' in p.casefold() for p in paths);coverage['core_files']=len(paths)
    if scope in ('ALL','ASSETS'):
        try: a=assets_check();checks['assets']=bool(a) and all(a.values());coverage['asset_pairs']=a
        except (OSError,ValueError,KeyError,TypeError):checks['assets']=False
    if scope in ('ALL','PRIVATE'):
        if private:
            try:coverage['private']=private_check(private);checks['private']=True
            except (OSError,ValueError,KeyError,TypeError,AssertionError,zipfile.BadZipFile):checks['private']=False;coverage['private']={'status':'FAILED'}
        else:coverage['private']={'status':'NOT_SUPPLIED'};checks.update({'private_supplied':False} if scope=='PRIVATE' else {})
    if scope=='ALL' and target.strip() and not private and checks and all(checks.values()):
        return {'status':'INCOMPLETE','scope':'ALL','checks':checks,'coverage':coverage,'message':'Private vault not supplied; full audit requires --private.','limitations':'Local deterministic checks only.'}
    return {'status':'VERIFIED' if checks and all(checks.values()) else 'FAILED','scope':target or 'ALL','checks':checks,'coverage':coverage,'limitations':'Local deterministic checks only; no external models, semantic review, licensing or security certification.'}
