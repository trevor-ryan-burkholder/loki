"""Explicit SQLite state, atomic transactions and append-only branch revisions."""
import json,re,sqlite3,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
BRANCHES=json.loads((ROOT/'continuity/branches.json').read_text())
TEMPLATE=json.loads((ROOT/'continuity/CHECKPOINT_TEMPLATE.json').read_text())
def norm(s):
    s=unicodedata.normalize('NFKC',s).casefold().replace('’',"'").replace("'",'')
    return re.sub(r'[^\w]+','-',s).strip('-')
ALIASES={}
for key,meta in BRANCHES.items():
    for alias in [key,*meta['aliases']]:
        n=norm(alias)
        if n in ALIASES and ALIASES[n]!=key:raise ValueError('Checkpoint alias collision')
        ALIASES[n]=key

def resolve(value):return ALIASES.get(norm(value))
def seed(branch):return json.loads((ROOT/BRANCHES[branch]['seed']).read_text())
def validate(d,branch):
    if not isinstance(d,dict) or set(d)!=set(TEMPLATE):raise ValueError('Checkpoint fields must match template')
    if d['branch_id']!=branch:raise ValueError('Branch mismatch')
    if d['status'] not in ('paused','active','draft','closed'):raise ValueError('Invalid status')
    for k,v in TEMPLATE.items():
        if isinstance(v,list) and not isinstance(d[k],list):raise ValueError('Expected list: '+k)
        if isinstance(v,dict) and not isinstance(d[k],dict):raise ValueError('Expected object: '+k)
        if v is None and d[k] is not None and not isinstance(d[k],str):raise ValueError('Expected string or null: '+k)
    if d['adult_eligibility'] not in ('unverified','verified_adult','non_adult'):raise ValueError('Invalid adult eligibility')
    if set(d['overlays'])!={'mirror_spectrum'} or not (d['overlays']['mirror_spectrum'] is None or type(d['overlays']['mirror_spectrum']) is bool):raise ValueError('Invalid overlay')
    if not all(isinstance(x,str) for x in d['provenance']) or not d['provenance']:raise ValueError('Provenance required')
    json.dumps(d,allow_nan=False)
    return d
class Store:
    def __init__(self,path):
        path=Path(path).resolve()
        if path==ROOT or ROOT in path.parents:raise ValueError('State must be outside immutable package')
        self.db=sqlite3.connect(path,timeout=10,isolation_level=None)
        self.db.executescript('CREATE TABLE IF NOT EXISTS revisions(id INTEGER PRIMARY KEY, branch TEXT NOT NULL, parent INTEGER, data TEXT NOT NULL); CREATE TABLE IF NOT EXISTS heads(branch TEXT PRIMARY KEY, revision INTEGER NOT NULL); CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY,value TEXT NOT NULL);')
    def close(self):self.db.close()
    def get(self,key,default=None):
        row=self.db.execute('SELECT value FROM settings WHERE key=?',(key,)).fetchone();return json.loads(row[0]) if row else default
    def put(self,key,value):self.db.execute('INSERT INTO settings VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value',(key,json.dumps(value)))
    def head(self,branch):
        row=self.db.execute('SELECT revision FROM heads WHERE branch=?',(branch,)).fetchone();return row[0] if row else None
    def read(self,branch):
        h=self.head(branch)
        if h is None:return seed(branch)
        row=self.db.execute('SELECT data FROM revisions WHERE id=? AND branch=?',(h,branch)).fetchone()
        if not row:raise ValueError('Invalid branch head')
        return validate(json.loads(row[0]),branch)
    def append(self,branch,data,parent):
        return self.db.execute('INSERT INTO revisions(branch,parent,data) VALUES(?,?,?)',(branch,parent,json.dumps(data,ensure_ascii=False,allow_nan=False))).lastrowid
    def sethead(self,branch,head):self.db.execute('INSERT INTO heads VALUES (?,?) ON CONFLICT(branch) DO UPDATE SET revision=excluded.revision',(branch,head))
    def save(self,branch,data):
        validate(data,branch);self.db.execute('BEGIN IMMEDIATE')
        try:
            parent=self.head(branch)
            if parent is None:parent=self.append(branch,seed(branch),None)
            h=self.append(branch,data,parent);self.sethead(branch,h);self.put('selected_branch',branch);self.db.execute('COMMIT');return h
        except BaseException:self.db.execute('ROLLBACK');raise
    def undo(self,branch):
        self.db.execute('BEGIN IMMEDIATE')
        try:
            h=self.head(branch);row=self.db.execute('SELECT parent FROM revisions WHERE id=? AND branch=?',(h,branch)).fetchone()
            if not row or row[0] is None:raise ValueError('No prior saved revision')
            self.sethead(branch,row[0]);self.db.execute('COMMIT');return row[0]
        except BaseException:self.db.execute('ROLLBACK');raise
