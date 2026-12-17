"""Deterministic standards portal. Imported HTML is escaped, never executed."""
from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
import re,html,json,sys,hashlib
ROOT=Path(__file__).resolve().parents[1]
SECTIONS=['hb-design-system','hb-canvas-and-symbols','hb-AI-policy','hb-elektroniker','hb-trading','hb-artificial-intelligence','hb-evangelism','hb-politics','global-navigation','global-studio-interface','global-accounts-and-trials','global-media-and-content','global-landing-pages','design-studio']
REPO='https://github.com/HephzibahBehulahHQ/HephzibahBehulahHQ-Brand-Rules'
def route(path):
 p=Path(path);parts=p.with_suffix('').parts
 if parts[-1].lower()=='readme':parts=parts[:-1]
 return '/standards/'+'/'.join(re.sub(r'[^a-z0-9]+','-',x.lower().removesuffix('.md')).strip('-') for x in parts)+'/'
def target(value,source):
 parts=urlsplit(html.unescape(value))
 if parts.scheme:return value if parts.scheme in ['https','http','mailto'] else '#'
 if parts.netloc:return '#'
 if not parts.path:return '#'+parts.fragment if parts.fragment else '#'
 if parts.path.startswith('/'):return value
 p=(ROOT/source.parent/unquote(parts.path)).resolve()
 if not p.is_relative_to(ROOT):return '#'
 rel=p.relative_to(ROOT)
 if p.is_dir():rel=rel/'README.md';p=ROOT/rel
 if p.suffix.lower()=='.md' and rel.parts[0] in SECTIONS and p.name!='AGENTS.md':return route(rel)+('#'+parts.fragment if parts.fragment else '')
 return REPO+'/blob/main/'+quote(str(rel),safe='/')+('#'+parts.fragment if parts.fragment else '')
def inline(text,source):
 s=html.escape(text)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 def link(m):return '<a href="'+html.escape(target(html.unescape(m[2]),source),quote=True)+'">'+m[1]+'</a>'
 s=re.sub(r'!?\[([^\]]+)\]\(([^)]+)\)',link,s)
 return re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
def markdown(text,source):
 out=[];paragraph=[];fenced=False;code=[];kind=None;table=[]
 def flush():
  if paragraph:out.append('<p>'+inline(' '.join(paragraph),source)+'</p>');paragraph.clear()
 def close_list():
  nonlocal kind
  if kind:out.append('</'+kind+'>');kind=None
 def flush_table():
  if not table:return
  rows=[[cell.strip() for cell in line.strip().strip('|').split('|')] for line in table]
  if len(rows)>1 and all(re.fullmatch(r'[: \-]+',cell) for cell in rows[1]):
   out.append('<div class="table-scroll"><table><thead><tr>'+''.join('<th scope="col">'+inline(cell,source)+'</th>' for cell in rows[0])+'</tr></thead><tbody>')
   for row in rows[2:]:out.append('<tr>'+''.join('<td>'+inline(cell,source)+'</td>' for cell in row)+'</tr>')
   out.append('</tbody></table></div>')
  else:
   for line in table:out.append('<p>'+inline(line,source)+'</p>')
  table.clear()
 for line in text.splitlines():
  if not fenced and line.startswith('|'):
   flush();close_list();table.append(line);continue
  flush_table()
  if line.startswith('```'):
   flush();close_list()
   if fenced:out.append('<pre><code>'+html.escape('\n'.join(code))+'</code></pre>');code=[]
   fenced=not fenced;continue
  if fenced:code.append(line);continue
  if not line.strip():flush();close_list();continue
  h=re.match(r'^(#{1,6})\s+(.+)$',line);item=re.match(r'^\s*(?:([-*])\s+|\d+\.\s+)(.+)$',line)
  if h:
   flush();close_list();level=min(6,len(h[1])+1);slug=re.sub(r'[^\w\s-]','',h[2].lower()).strip().replace(' ','-');out.append(f'<h{level} id="{html.escape(slug,quote=True)}">{inline(h[2],source)}</h{level}>')
  elif item:
   flush();nextkind='ul' if item[1] else 'ol'
   if kind!=nextkind:close_list();out.append('<'+nextkind+'>');kind=nextkind
   out.append('<li>'+inline(item[2],source)+'</li>')
  elif line.startswith('|'):
   flush();close_list()
   if not re.fullmatch(r'[| :\-]+',line):out.append('<p class="table-row">'+inline(line.strip('|').strip(),source)+'</p>')
  elif line.strip() in ['---','***']:flush();close_list();out.append('<hr>')
  else:paragraph.append(line)
 flush();close_list();flush_table()
 if fenced:out.append('<pre><code>'+html.escape('\n'.join(code))+'</code></pre>')
 return '\n'.join(out)
def chrome():
 nav=json.loads((ROOT/'global-navigation/navigation.config.json').read_text())
 brands=''.join('<a class="brand" title="'+b['name']+'" aria-label="'+b['name']+'" href="'+html.escape(b['url'],quote=True)+'"><span aria-hidden="true">'+b['icon']+'</span><span class="brand-name">'+b['name']+'</span></a>' for b in nav['brands'])
 head='<a class="skip" href="#content">Skip to content</a><header><a class="identity" href="/"><img width="68" height="40" src="/assets/images/hephzibah-behulah-banner.jpg" alt="Hephzibah Behulah"><span>HEPHZIBAH<br>BEHULAH</span></a><nav aria-label="Our five brands">'+brands+'</nav><a class="library-link" href="/#studio">Studio →</a><a class="library-link" href="/standards/">Standards</a><button type="button" id="theme" aria-label="Change colour theme" title="Change colour theme">◐</button></header>'
 foot='<footer><strong>HEPHZIBAH BEHULAH</strong><nav aria-label="Our five brands">'+brands+'</nav><nav aria-label="Contact and social links">'+''.join('<a href="'+html.escape(x['url'],quote=True)+'">'+x['name']+'</a>' for x in nav['footer'])+'</nav></footer>'
 return head,foot
def page(title,body):
 head,foot=chrome()
 return '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="dark light"><title>'+html.escape(title)+' | HB Global Foundations</title><link rel="stylesheet" href="/assets/standards.css?v='+hashlib.sha256((ROOT/'assets/standards.css').read_bytes()).hexdigest()[:16]+'"><script defer src="/assets/standards.js?v='+hashlib.sha256((ROOT/'assets/standards.js').read_bytes()).hexdigest()[:16]+'"></script></head><body>'+head+'<main id="content">'+body+'</main>'+foot+'</body></html>\n'
def outputs():
 result={};items=[]
 for folder in SECTIONS:
  for path in sorted((ROOT/folder).rglob('*.md')):
   if path.name=='AGENTS.md':continue
   rel=path.relative_to(ROOT);text=path.read_text();title=next((x.lstrip('# ').strip() for x in text.splitlines() if x.startswith('# ')),path.stem)
   output=Path(unquote(route(rel)).lstrip('/'))/'index.html';source=REPO+'/blob/main/'+quote(str(rel),safe='/')
   rendered='<pre><code>'+html.escape(text)+'</code></pre>' if str(rel)=='hb-AI-policy/templates/product-AGENTS.md' else markdown(re.sub(r'^# [^\n]+\n?', '', text, count=1),rel)
   body='<p class="eyebrow">GLOBAL FOUNDATIONS / '+html.escape(folder)+'</p><p><a href="/standards/">All standards</a> · <a href="'+source+'">View source</a></p><h1>'+html.escape(title)+'</h1><article>'+rendered+'</article>'
   result[output]=page(title,body);items.append((folder,title,route(rel)))
 cards=''.join('<li data-search="'+html.escape(folder+' '+title,quote=True)+'"><small>'+html.escape(folder)+'</small><a href="'+url+'">'+html.escape(title)+'</a></li>' for folder,title,url in items)
 result[Path('standards/index.html')]=page('Standards library','<p class="eyebrow">ONE COMPANY / FIVE CONNECTED BRANDS</p><h1>Build with a shared foundation.</h1><p class="lead">Brand standards, engineering governance and product templates. Each product keeps its independent application, accounts and deployment.</p><label for="filter">Find a standard</label><input id="filter" type="search" placeholder="Canvas, Studio, navigation, accounts…"><p id="results" role="status">'+str(len(items))+' documents</p><ul class="cards">'+cards+'</ul>')
 # The HQ overview is one fixed workspace. Documents open in its internal reader.
 head,foot=chrome();head=head.replace('<a class="skip" href="#content">Skip to content</a>','').replace('<header>','<header class="foundation-header">').replace('href="/standards/"','href="#standards"');foot=foot.replace('<footer>','<footer class="foundation-footer">')
 corporate=(ROOT/'design-studio/hq.html').read_text()
 corporate=corporate.replace('<!--HQ_HEADER-->',head).replace('<!--HQ_FOOTER-->',foot)
 document_index=json.dumps([{'folder':folder,'title':title,'url':url} for folder,title,url in items],ensure_ascii=False).replace('<','\\u003c')
 corporate=corporate.replace('<!--HQ_INDEX-->',document_index)
 for asset in ['company-chrome.css','hq-workspace.css','standards.js','hq-workspace.js']:
  digest=hashlib.sha256((ROOT/'assets'/asset).read_bytes()).hexdigest()[:16]
  tag='<link rel="stylesheet" href="/assets/'+asset+'?v='+digest+'">' if asset.endswith('.css') else '<script defer src="/assets/'+asset+'?v='+digest+'"></script>'
  corporate=corporate.replace('</head>',tag+'</head>')
 # Rebuild the notebook's local reference Studio with exactly the same company chrome.
 studio=(ROOT/'design-studio/interface.html').read_text()
 studio_header=head.replace('id="theme"','id="studio-ui-theme"')
 studio=studio.replace('<!--STUDIO_HEADER-->',studio_header).replace('<!--STUDIO_FOOTER-->',foot)
 corporate=re.sub(r'<!--HB_STUDIO_START-->.*?<!--HB_STUDIO_END-->', '', corporate, flags=re.S)
 corporate=re.sub(r'<link[^>]+href="/assets/design-studio.css[^>]+>\s*', '', corporate)
 corporate=re.sub(r'<script[^>]+src="/assets/design-studio.js[^>]+></script>\s*', '', corporate)
 css_hash=hashlib.sha256((ROOT/'assets/design-studio.css').read_bytes()).hexdigest()[:16]
 js_hash=hashlib.sha256((ROOT/'assets/design-studio.js').read_bytes()).hexdigest()[:16]
 corporate=corporate.replace('</head>','<link rel="stylesheet" href="/assets/design-studio.css?v='+css_hash+'"><script defer src="/assets/design-studio.js?v='+js_hash+'"></script></head>')
 corporate=corporate.replace('</body>','<!--HB_STUDIO_START-->'+studio+'<!--HB_STUDIO_END--></body>')
 result[Path('index.html')]=corporate
 return result
def build(check=False):
 result=outputs();errors=[]
 for relative,content in result.items():
  path=ROOT/relative
  if check:
   if not path.exists() or path.read_text()!=content:errors.append(str(relative))
  else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content)
 actual=set((ROOT/'standards').rglob('index.html')) if (ROOT/'standards').exists() else set()
 errors.extend(str(p.relative_to(ROOT)) for p in actual-{ROOT/p for p in result})
 if errors:raise SystemExit('Generated standards differ: '+', '.join(errors))
 print(('Checked' if check else 'Generated')+' '+str(len(result))+' standards pages')
if __name__=='__main__':build('--check' in sys.argv)
