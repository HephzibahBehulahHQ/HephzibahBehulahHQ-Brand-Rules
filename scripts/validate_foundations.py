"""Validate complete imports and current links without modifying source files."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
import hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  for key in ['href','src']:
   if attrs.get(key):self.links.append(attrs[key])
def validate(root=ROOT):
 manifest=json.loads((root/'migration/source-manifest.json').read_text());errors=[]
 if len(manifest['sources'])!=8 or len(manifest['files'])!=54:errors.append('Unexpected source coverage')
 for f in manifest['files']:
  path=root/f['snapshotPath'];data=path.read_bytes()
  if len(data)!=f['bytes'] or hashlib.sha256(data).hexdigest()!=f['sha256'] or hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=f['sourceBlob']:errors.append('Snapshot changed: '+f['snapshotPath'])
  if not (root/f['activePath']).is_file():errors.append('Missing active source: '+f['activePath'])
 secret=re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b')
 old='https://github.com/HephzibahBehulahHQ/(?:'+ '|'.join(re.escape(s['name']) for s in manifest['sources'])+r')(?=[/\s)"#]|$)'
 for p in root.rglob('*'):
  if not p.is_file() or '.git' in p.parts or '__pycache__' in p.parts or 'migration' in p.relative_to(root).parts:continue
  if p.suffix.lower() not in ['.md','.json','.html','.css','.js','.yml']:continue
  text=p.read_text()
  if secret.search(text):errors.append('Credential-shaped content: '+str(p.relative_to(root)))
  if p.suffix=='.json':
   try:json.loads(text)
   except ValueError:errors.append('Invalid JSON: '+str(p.relative_to(root)))
  if re.search(old,text):errors.append('Unmigrated active GitHub URL: '+str(p.relative_to(root)))
  if p.suffix.lower()=='.md' and str(p.relative_to(root))!='hb-AI-policy/templates/product-AGENTS.md':
   clean=re.sub(r'```.*?```','',text,flags=re.S)
   for value in re.findall(r'!?\[[^\]]+\]\(([^)]+)\)',clean):
    value=value.strip('<>');u=urlsplit(value)
    if u.scheme or u.netloc or not u.path:continue
    target=(p.parent/unquote(u.path)).resolve()
    if not target.is_relative_to(root) or not target.exists():errors.append('Missing Markdown target: '+str(p.relative_to(root))+' -> '+value)
  if p.suffix=='.html':
   parser=Links();parser.feed(text)
   for value in parser.links:
    u=urlsplit(value)
    if u.scheme or u.netloc or not u.path:continue
    target=root/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)
    if target.is_dir():target=target/'index.html'
    if not target.exists():errors.append('Missing HTML asset/page: '+str(p.relative_to(root))+' -> '+value)
 nav=json.loads((root/'global-navigation/navigation.config.json').read_text())
 if [b['name'] for b in nav['brands']]!=['Elektroniker','Trading','AI','Evangelist','Politics']:errors.append('Brand order changed')
 if len(nav['footer'])!=9:errors.append('Official footer destinations missing')
 if (root/'CNAME').read_text().strip()!='hephzibahbehulahhq.hephzibahbehulah.com':errors.append('CNAME changed')
 if errors:raise ValueError('\n'.join(sorted(set(errors))))
 return {'sources':8,'exactSourceFiles':54,'generatedPages':len(list((root/'standards').rglob('index.html'))),'sourceLinksAndJSON':'passed'}
if __name__=='__main__':
 try:print(json.dumps(validate()))
 except Exception as e:print(e);sys.exit(1)
