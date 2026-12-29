#!/usr/bin/env python3
"""Comprueba publicación, rutas internas y requisitos del contenido."""
from pathlib import Path
from functools import lru_cache
from html.parser import HTMLParser
from urllib.parse import urlparse,unquote,parse_qs,urljoin
from collections import deque
import json,sys,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'content'))
from articles import ARTICLES
from piscinas import site as pools, TILES, EDGES
from albanileria import site as masonry
sites={site.path:site for site in (pools,masonry)}
from zonas import ZONAS, OBRAS, MAPA, district_art
from services import SERVICES
from oficios import TRABAJOS, BY_GUIDE, path_for, study, SANIDAD
import presupuesto_piscina
from faq import FAQ
from related import RELATIONS
from search import SEARCH
from decisions import DECISIONS
from estudio import NOTICES, DOMAIN, PHONE, AREAS, first_notice
assert set(SEARCH)==set(DECISIONS)=={a['slug'] for a in ARTICLES}
assert len(set(a[0] for a in SEARCH.values()))==len(set(a[1] for a in SEARCH.values()))==len(ARTICLES)
covers=json.loads((ROOT/'content/covers.json').read_text())
assert set(covers)==set(SEARCH)
assert len({cover['keyword'].casefold() for cover in covers.values()})==len(ARTICLES)
assert len({cover['alt'] for cover in covers.values()})==len(ARTICLES)
for key in ('consult','example'):
 assert len({c[key].strip() for c in covers.values() if c[key].strip()})==len(ARTICLES),key
hints=[c['example'] for c in covers.values()]
hints.extend(a['ask'] for site in sites.values() for a in site.guides)
assert len({hint.strip().casefold() for hint in hints if hint.strip()})==len(hints),'Ayuda del formulario vacía o repetida'
assert len(ARTICLES)>=75 and len(pools.guides)>=45 and len(masonry.guides)>=31
prices=json.loads((ROOT/'content/prices.json').read_text())
districts=[name for area in prices['provincia'] for name in area['partidos']]+prices['consultar']
assert len(districts)==len(set(districts)) and 'Bahía Blanca' not in districts
assert all(isinstance(t,int) and t>=0 for t in [prices['capital']]+[a['km'] for a in prices['provincia']])
phone=json.loads((ROOT/'site_config.json').read_text())['phone']
assert PHONE!=phone
assert 'TEL;TYPE=CELL,VOICE:+'+PHONE in (ROOT/'assets/estudio/contacto.vcf').read_text()
assert (ROOT/'assets/fonts/lora.woff2').is_file()
gallery=json.loads((ROOT/'content/gallery.json').read_text())
assert set(RELATIONS)==set(range(len(ARTICLES)))
assert set(j for related in RELATIONS.values() for j in related)==set(range(len(ARTICLES)))
for i, related in RELATIONS.items():
 assert len(related)==len(set(related))==3 and i not in related
assert set(FAQ)=={a['slug'] for a in ARTICLES}
BASE=json.loads((ROOT/'site_config.json').read_text())['base_url'].rstrip('/')
errors=[]
class Doc(HTMLParser):
 def __init__(self,text):
  super().__init__(); self.links=[];self.ids=set();self.headings=0;self.canonical=[];self.image_alts=[];self.wa=0;self.schema=[];self.in_schema=False
  self.anchors=[];self.divs=[];self.notices=[];self.study_links=[];self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  for key in ('aria-label','title','alt','data-phone','content'):
   if phone[-10:] in re.sub(r'\D','',a.get(key) or ''):raise ValueError('Número de WEC en '+key)
  if tag=='div':
   self.divs.append(a)
   if 'data-notice' in a:self.notices.append(a)
  if a.get('id'):
   assert a['id'] not in self.ids,'Identificador repetido '+a['id']
   self.ids.add(a['id'])
  if tag=='a' and 'href' in a:self.anchors.append(a['href'])
  if tag=='h1':self.headings+=1
  if tag in ['source','img'] and a.get('srcset'):
   self.links.extend(item.strip().split()[0] for item in a['srcset'].split(','))
  if a.get('data-texture'):self.links.append(a['data-texture'])
  if tag in ['a','link','script','img','image']:
   val=a.get('href') if tag in ['a','link','image'] else a.get('src')
   if val is not None:self.links.append(val)
  if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
  if tag=='img' and 'alt' not in a:self.image_alts.append(a)
  if tag=='a':
   notice=next((el['data-notice'] for el in self.divs if 'data-notice' in el),None)
   if notice and any(el.get('id')=='publicidad' for el in self.divs):
    self.study_links.append((notice,a))
   elif urlparse(a.get('href','')).netloc=='wa.me':
    assert urlparse(a['href']).path=='/'+phone and 'wa-link' in a['class'].split(),a['href']
    draft=parse_qs(urlparse(a['href']).query)['text'][0]
    assert draft.startswith('*WEC · ') and '```'+'·'*25+'```' in draft, draft
    assert a.get('data-topic','') in draft and '$' not in draft, draft
    self.wa+=1
  if tag=='script' and a.get('type')=='application/ld+json':self.in_schema=True
 def handle_endtag(self,tag):
  if tag=='script':self.in_schema=False
  if tag=='div':self.divs.pop()
 def handle_data(self,data):
  if self.in_schema:self.schema.append(json.loads(data))
  if phone[-10:] in re.sub(r'\D','',data):raise ValueError('Número de WEC fuera del enlace de WhatsApp')
@lru_cache(None)
def read_doc(f):
 return Doc(f.read_text())
def validate_contact(f):
 d=read_doc(f)
 rel=f.relative_to(ROOT).as_posix()
 text=f.read_text()
 if not d.wa:errors.append(f'{rel}: WhatsApp missing')
 scripts=[urlparse(url).path.split('assets/')[-1] for url in d.links if 'assets/' in url and urlparse(url).path.endswith('.js')]
 assert scripts[0]=='ticket.js' and scripts[-1]=='site.js',rel
 if text.count('class="button floating wa-link"')!=1:errors.append(f'{rel}: WhatsApp flotante')
 if not {'consulta','consulta-form','wec-picker','picker-list','picker-title'}<=d.ids:errors.append(f'{rel}: formulario de contacto')
 if '"telephone"' in text or 'data-phone=' in text or 'class="bar-phone"' in text:errors.append(f'{rel}: teléfono de WEC')
 if '<meta name="format-detection" content="telephone=no">' not in text:errors.append(f'{rel}: detección de teléfono')
 for link in d.links:
  u=urlparse(link)
  if u.scheme=='tel' and u.path not in ('911','103','08003330160'):errors.append(f'{rel}: teléfono')
for f in (ROOT/'404.html',ROOT/'404/index.html'):
 validate_contact(f)
trade_paths={path_for(key):key for key in TRABAJOS}
site_files=[f for name in sites for f in ROOT.glob(name+'/**/index.html')]
files=[*site_files,ROOT/'index.html',*ROOT.glob('guias/**/index.html'),*ROOT.glob('servicios/**/index.html'),ROOT/'trabajos/index.html',*ROOT.glob('zonas/**/index.html'),ROOT/'informacion/index.html']
for f in files:
 try:d=read_doc(f)
 except Exception as e:errors.append(f'{f}: HTML/schema {e}');continue
 rel=f.relative_to(ROOT).as_posix().removesuffix('index.html')
 if d.headings!=1:errors.append(f'{rel}: H1 count {d.headings}')
 if d.canonical!=[BASE+'/'+rel]:errors.append(f'{rel}: canonical {d.canonical}')
 if not d.schema:errors.append(f'{rel}: schema')
 validate_contact(f)
 section=rel.split('/')[0]
 text=f.read_text()
 if section in sites:
  assert not any(mark in text for mark in ('data-fee=', 'id="quote"', '5491151063817','noindex','data-price=')),rel
  assert 'assets/especialidad.css' in text and f'assets/{section}/{section}.css' in text,rel
  assert f'data-placement="{section}-flotante"' in text,rel
  assert (f'assets/{section}/{section}.js' in text)==(rel==section+'/'),rel
  assert {'Capital Federal','Provincia de Buenos Aires',*districts} <= set(re.findall(r'<option value="([^"]+)"',text)),rel
 elif section=='zonas' and rel.count('/')==2:
  field=OBRAS[f.parent.name]['links'][0][0]
  assert any(link.endswith({'a':'#medidas','p':'#muestras','s':'#presupuesto'}[field]) for link in d.links),rel
 elif not any('presupuesto' in link for link in d.links):errors.append(f'{rel}: calculator')
 if rel in ('','piscinas/','albanileria/'):
  assert text.count('<details name="faq">')==text.count('<details name="faq"><summary>')>=5,rel
 if re.fullmatch(r'(?:(?:albanileria|piscinas)/)?guias/[^/]+/',rel):
  figure=text.split('<figure class="article-image">',1)[1].split('</figure>')[0]
  assert 'type="image/avif"' in figure and '.webp' in figure and 'fetchpriority="high"' in figure,rel
 if rel!=presupuesto_piscina.PATH and rel not in trade_paths and not re.fullmatch(r'zonas/[^/]+/',rel) and not re.fullmatch(r'guias/[^/]+/',rel.removeprefix(section+'/') if section in sites else rel):
  assert not d.notices and 'publicidad' not in d.ids and not any('assets/estudio/' in link for link in d.links), rel
 if d.image_alts:errors.append(f'{rel}: alt missing')
 for link in d.links:
  u=urlparse(link)
  if u.scheme or u.netloc:continue
  if not u.path:
   if u.fragment and unquote(u.fragment) not in d.ids:errors.append(f'{rel}: missing anchor {link}')
   continue
  target=(f.parent/unquote(u.path)).resolve()
  if target.is_dir():target=target/'index.html'
  if not target.exists():errors.append(f'{rel}: broken link {link}')
  if u.fragment and target.suffix=='.html' and target.exists() and unquote(u.fragment) not in read_doc(target).ids:errors.append(f'{rel}: broken target anchor {link}')
home=(ROOT/'index.html').read_text()
for marker in ['swiper-container-hero','announcement-bar','id="header"','id="proyectos"','id="como-trabajamos"','id="sobre-nosotros"']:
 assert marker in home, ('Diseño original ausente',marker)
assert 'hero-stamp' not in home and 'brand-symbol' not in home
assert '↗' not in (ROOT/'guias/pozo-ciego-desmoronado/index.html').read_text()
article_files=list(ROOT.glob('guias/*/index.html'))
assert len(article_files)==len(ARTICLES)
assert {p.parent.name for p in article_files}==set(SEARCH)
assert 'id="quote"' in home
assert 'id="calcular-pozo-y-camara"' in home
example=(ROOT/'guias/precio-pozo-ciego-y-camara-septica/index.html').read_text()
assert '#calcular-pozo-y-camara' in example
for f in [*article_files, ROOT/'guias/index.html']:
 assert not re.search(r'\{(?:ejemplo_\w+|mes_precios)\}',f.read_text()),f
assert 'assets/guias/medidas-pozo.svg' in (ROOT/'guias/profundidad-pozo-ciego/index.html').read_text()
assert '#calcular-tendido' in (ROOT/'guias/cambio-cano-camara-pozo-ciego/index.html').read_text()
from html import escape, unescape
assert json.loads(unescape(home.split('data-wells="')[1].split('"')[0]))==prices['pozo']
assert '$' not in home.split('<form id="quote"')[1].split('</form>')[0]
meter=prices['metro']
earth=meter['primaria']+meter['zanjeo']
assert 'valores de prueba' not in home.lower() and 'data-demo=' not in home
assert 'id="precios"' in (ROOT/'informacion/index.html').read_text()
for source,link in prices['fuentes'].values():
 assert link in (ROOT/'informacion/index.html').read_text()
for price in [*prices['camara'].values(),prices['biodigestor'],earth,round(earth+meter['picado_m2']*meter['franja'])]:
 assert f'data-price="{price}"' in home
for place in districts:assert f'value="{place}"' in home
# Cotejar la zona asociada a cada valor, incluso las que no suman traslado.
distances={place:g['km'] for g in prices['provincia'] for place in g['partidos']}
distances['Capital Federal']=prices['capital']
fees={unescape(name):int(fee) for name,fee in re.findall(r'<option value="([^"]+)" data-fee="(\d+)"',home)}
assert home.count('data-fee=')==len(fees)==len(distances)
assert fees=={name:km*prices['movilidad_km'] for name,km in distances.items()}
for item in prices['consultar']:
 assert f'value="{item}" data-fee=' not in home
for low,high in prices['albanileria'].values():
 assert f'data-range="{low},{high}"' in (ROOT/'albanileria/index.html').read_text()
for p in gallery:assert (ROOT/'assets'/p['file']).exists()
assert len({a['title'] for a in ARTICLES})==len(ARTICLES)
library=(ROOT/'guias/index.html').read_text()
assert f'{len(ARTICLES)} artículos' in library and f'Ver los {len(ARTICLES)} artículos' in home
collection=next(x for x in read_doc(ROOT/'guias/index.html').schema[0]['@graph'] if x['@type']=='CollectionPage')
items=collection['mainEntity']['itemListElement']
assert len(items)==collection['mainEntity']['numberOfItems']==len(ARTICLES)
assert [i['url'] for i in items]==[BASE+'/guias/'+s+'/' for s in re.findall(r'class="guide-card" href="../guias/([^/]+)/"',library)]
def check_ads(text,article,prefix,doc):
 slug=article['slug']
 assert text.count('id="publicidad"')==1 and text.index('id="parte-2"') < text.index('id="publicidad"') < text.index('id="parte-3"'),slug
 assert [a['data-notice'] for a in doc.notices]==list(NOTICES),slug
 assert [a['data-notice'] for a in doc.notices if a['aria-hidden']=='false']==[first_notice(article)],slug
 assert all(('inert' in a)==(a['aria-hidden']=='true') for a in doc.notices),slug
 assert text.count('aria-controls="aviso-')==len(NOTICES) and 'data-nosnippet' in text,slug
 assert 'assets/estudio/avisos.css' in text and 'assets/estudio/avisos.js' in text,slug
 chats=[];areas=set()
 for key,a in doc.study_links:
  url=urlparse(a['href'])
  assert 'wa-link' not in a['class'].split(),slug
  if a['class']=='cya-save':
   assert url.path==prefix+'assets/estudio/contacto.vcf' and 'download' in a,slug
   continue
  assert url.scheme=='https' and 'sponsored' in a['rel'].split() and 'noopener' in a['rel'].split(),slug
  query=parse_qs(url.query)
  if a['class']=='cya-chat':
   assert url.netloc=='wa.me' and url.path=='/'+PHONE,slug
   message=query['text'][0]
   assert article['title'] in message and NOTICES[key] in message,slug
   chats.append(key)
  else:
   assert url.netloc==DOMAIN and query['utm_content']==[key+'_'+slug],slug
   if a['class']=='cya-area':areas.add(url.path.lstrip('/'))
 assert chats==list(NOTICES) and areas==set(AREAS.values()),slug

assert set(OBRAS)==set(ZONAS)==set(MAPA)-{'brandsen'}
assert {d['name'] for d in ZONAS.values()}=={'Capital Federal',*districts}-set(prices['consultar'])
assert len(ZONAS['caba']['towns'])==48
assert set((ROOT/'zonas').glob('*/index.html'))=={ROOT/'zonas'/x/'index.html' for x in ZONAS}
area_page=(ROOT/'zonas/index.html').read_text()
work_select=area_page.split('id="area-work">')[1].split('</select>')[0]
work_paths=re.findall(r'<option value="\.\./([^"]+)">',work_select)
assert len(work_paths)==len(set(work_paths)) and set(work_paths)==set(trade_paths)|{'servicios/'+slug+'/' for slug in SERVICES}
assert all((ROOT/p/'index.html').exists() for p in work_paths)
for field in ['title','desc','lead','heading','scope','check','context']:
 assert len(set(item[field] for item in OBRAS.values()))==len(ZONAS)
for slug,d in ZONAS.items():
 view=ROOT/'zonas'/slug/'index.html'
 markup=view.read_text()
 data=read_doc(view)
 assert f'href="{slug}/"' in area_page
 assert 'data-partido="'+escape(d['name'])+'"' in area_page
 assert 'data-district="'+escape(d['name'])+'"' in markup and d['source'] in markup
 assert len(OBRAS[slug]['tasks'])==3 and len(OBRAS[slug]['links'])==3
 assert 'id="pedido"' in markup and 'noindex' not in markup and 'assets/zonas.js' in markup
 service=next(node for node in data.schema[0]['@graph'] if node['@type']=='Service')
 assert service['areaServed']['name']==('Ciudad Autónoma de Buenos Aires' if slug=='caba' else 'Partido de '+d['name'])
 check_ads(markup,district_art(slug),'../../',data)

for field in ['title','short','desc','summary','lead','question','review','case','price','detail']:
 assert len(set(item[field] for item in TRABAJOS.values()))==len(TRABAJOS),field
assert set(BY_GUIDE)<=(set(SEARCH)|set(pools.index)|set(masonry.index))
for route,job in trade_paths.items():
 item=TRABAJOS[job]
 htmlpath=ROOT/route/'index.html'
 doc=read_doc(htmlpath)
 text=htmlpath.read_text()
 assert item['title'] in text and item['desc'] in text
 assert len(item['tasks'])==3 and len(item['guides'])>=2 and len(item['refs'])>=2
 assert all(escape(v) in text for v in item['tasks'])
 assert 'assets/zonas.js' in text and 'id="pedido"' in text and 'noindex' not in text
 assert any(node['@type']=='Service' and node['name']==item['title'] for node in doc.schema[0]['@graph'])
 assert all('guias/'+slug+'/' in text for slug in item['guides'])
 assert job+'/' in (htmlpath.parent.parent/'index.html').read_text()
 check_ads(text,study(job),'../'*route.count('/'),doc)
for site in [pools,masonry]:
 for slug in site.index:
  assert slug in BY_GUIDE,slug
  key=BY_GUIDE[slug]
  assert path_for(key).startswith(site.path+'/')
  assert 'href="../../servicios/'+key+'/"' in (ROOT/site.path/'guias'/slug/'index.html').read_text()
pool_calculator=ROOT/presupuesto_piscina.PATH/'index.html'
pool_markup=pool_calculator.read_text()
check_ads(pool_markup,presupuesto_piscina.AD,'../../',read_doc(pool_calculator))
assert 'id="pool-quote"' in pool_markup and 'piscinas/calculadora.js' in pool_markup
assert '$' not in pool_markup.split('id="pool-quote"')[1].split('</form>')[0]
assert 'data-costs="'+','.join(map(str,prices['piscinas']['pintura']+[prices['piscinas']['venecitas']]))+'"' in pool_markup
records={a['slug']:a for a in ARTICLES}
for f in article_files:
 text=f.read_text()
 slug=f.parent.name
 article=records[slug]
 assert f'href="../guias/{slug}/"' in library
 assert 'noindex' not in text and '](' not in text,slug
 assert re.search(r'<a href="\.\./[a-z0-9-]+/">', text.split('<div class="article-body">')[1].split('<aside')[0]),slug
 doc=read_doc(f)
 check_ads(text,article,'../../',doc)
 assert 'data-placement="article"' in text
 assert 'data-topic="'+escape(article['title'])+'"' in text
 data=next(x for x in doc.schema[0]['@graph'] if x['@type']=='Article')
 assert data['headline']==article['title'] and data['name']==SEARCH[slug][0]
 assert data['url']==data['mainEntityOfPage']==BASE+'/guias/'+slug+'/'
 assert data['image']==BASE+'/assets/guias/'+slug+'.webp'
 assert data['description']==SEARCH[slug][1] and covers[slug]['keyword'] in data['keywords']
 assert data['datePublished']<=data['dateModified'] and f'''<meta property="article:published_time" content="{data['datePublished']}">''' in text
 assert '<title>'+escape(data['name'])+' | WEC</title>' in text
 assert '<meta name="description" content="'+escape(data['description'])+'">' in text
 assert '<meta property="og:url" content="'+data['url']+'">' in text
 assert '<meta property="og:image" content="'+data['image']+'">' in text
 assert len(set(x[0] for x in [*article['sections'],FAQ[slug],DECISIONS[slug]]))==5

 assert all(('assets/'+p['file']) in text for p in gallery)
 for suffix in ['.webp','-sm.webp']:
  photo='assets/guias/'+f.parent.name+suffix
  assert photo in text and (ROOT/photo).is_file()
 assert 'class="article-image"' in text and 'data-placement="intro"' in text
 assert escape(covers[slug]['consult']) in text and 'placeholder="'+escape(covers[slug]['example'])+'"' in text,slug
 assert escape(DECISIONS[slug][0]) in text and escape(SEARCH[slug][1]) in text
 if 'class="button floating wa-link"' not in text:errors.append(f'{f.name}: floating WhatsApp missing')
 if '>Trabajos realizados</h2>' not in text:errors.append(f'{f.name}: gallery missing')
 if text.count('class="gallery-link"')!=len(gallery):errors.append(f'{f.name}: photo count')
 if text.count('class="guide-card"')!=3:errors.append(f'{f.name}: related guides count')
# Especialidades con su propia portada, herramienta y colección de artículos.
for section,site in sites.items():
 root=ROOT/section
 cover=(root/'index.html').read_text()
 guides_page=(root/'guias/index.html').read_text()
 slugs={a['slug'] for a in site.guides}
 for key in ('key','slug','title','seo','keyword','description'):
  assert len({a[key].casefold() for a in site.guides})==len(site.guides),key
 trade_files={ROOT/path/'index.html' for path in trade_paths if path.startswith(section+'/')}
 if site is pools: trade_files.add(ROOT/presupuesto_piscina.PATH/'index.html')
 assert set(root.rglob('index.html'))==trade_files | {root/'index.html',root/'guias/index.html',root/'servicios/index.html'} | {
  root/'guias'/slug/'index.html' for slug in slugs}
 assert f'href="../{section}/"' in (ROOT/'servicios/index.html').read_text()
 assert {s for a in site.guides for s in a['related']}==slugs
 assert cover.count('class="swiper-slide ')==3
 assert guides_page.count('class="guide-card"')==len(site.guides)
 collection=next(node for node in read_doc(root/'guias/index.html').schema[0]['@graph'] if node['@type']=='CollectionPage')
 items=collection['mainEntity']['itemListElement']
 assert collection['mainEntity']['numberOfItems']==len(items)==len(site.guides)
 assert [item['url'] for item in items]==[BASE+f'/{section}/guias/'+g['slug']+'/' for g in site.guides]
 if site is pools:
  assert len(TILES)==len(set(TILES)) and len(EDGES)==len(set(EDGES))
  assert cover.count('data-name="')==len(TILES)+len(EDGES)
  assert 'class="pool-views"' in cover and 'class="detail"' in cover
  for code,names,chosen in [('v', TILES,2),('b', EDGES,1)]:
   for i,label in enumerate(names,1):
    sample=f'../assets/piscinas/muestras/{code}{i}.webp'
    assert f'data-texture="{sample}"' in cover and f'src="../assets/opt/muestras/{code}{i}.webp"' in cover and f'<span>{label}</span>' in cover,sample
   assert f'href="../assets/piscinas/muestras/{code}{chosen}.webp"' in cover
  assert 'class="sample-controls"' not in cover
  assert all(m in cover for m in ('id="muestras"','id="tile-image"','id="edge-image"'))
 if site is masonry:
  assert {'surface','ancho','segunda','medidas','measure-hint'} <= read_doc(root/'index.html').ids
 for name in site.photos:
  for ext in ('.webp','-sm.webp'):
   assert (ROOT/'assets'/section/(name+ext)).is_file(),name
 assert f'href="../{site.other[0]}/"' in cover
 for a in site.guides:
  slug=a['slug']
  f=root/'guias'/slug/'index.html'
  text=f.read_text()
  doc=read_doc(f)
  check_ads(text,a,'../../../',doc)
  assert 'placeholder="'+escape(a['ask'])+'"' in text,slug
  tool=site.guide_tools.get(slug,(site.tool,site.tool_link))[0]
  assert f'href="../../{tool}"' in text and text.count('class="guide-card"')==3,slug
  assert '](' not in text and re.search(r'<a href="\.\./[a-z0-9-]+/">', text.split('<div class="article-body">')[1].split('<aside')[0]),slug
  assert f'href="../../{section}/guias/{slug}/"' in guides_page,slug
  assert len(set(a['related']))==3 and slug not in a['related'],slug
  assert all(f'href="../../../{section}/guias/{s}/"' in text for s in a['related']),slug
  assert len(set(h for h,p in a['sections']))==4 and a['sources'],slug
  assert all(escape(site.sources[k][1]) in text for k in a['sources']),slug
  assert 'data-topic="'+escape(a['title'])+'"' in text and f'data-placement="{section}-articulo"' in text,slug
  data=next(x for x in doc.schema[0]['@graph'] if x['@type']=='Article')
  assert data['headline']==a['title'] and data['name']==a['seo'],slug
  assert data['url']==data['mainEntityOfPage']==BASE+f'/{section}/guias/'+slug+'/',slug
  assert data['image']==BASE+f'/assets/{section}/'+a['photo']+'.webp',slug
  assert data['description']==a['description'] and a['keyword'] in data['keywords'],slug
  assert data['datePublished']<=data['dateModified'],slug
  assert '<title>'+escape(a['seo'])+' | WEC</title>' in text,slug
  assert '<meta name="description" content="'+escape(a['description'])+'">' in text,slug
  assert '<meta property="og:url" content="'+data['url']+'">' in text,slug
  assert '<meta property="og:image" content="'+data['image']+'">' in text,slug
  if a['photo'] in site.generated:assert '<figcaption>Imagen ilustrativa · IA</figcaption>' in text,slug
urls=ET.parse(ROOT/'sitemap.xml').getroot()
assert len(urls)==len(files), (len(urls),len(files))
assert {u[0].text for u in urls}=={BASE+'/'+f.relative_to(ROOT).as_posix().removesuffix('index.html') for f in files}
# Solo enlaces HTML visibles para el rastreador. No cuentan el sitemap ni el JSON-LD.
paths={BASE+'/'+f.relative_to(ROOT).as_posix().removesuffix('index.html'):f for f in files}
unique={'título':set(),'descripción':set(),'H1':set()}
edges={}
for url,source in paths.items():
 raw=source.read_text()
 assert 'noindex' not in raw.lower(),url
 for name,pattern in [('título',r'<title>([^<]+)</title>'),('descripción',r'<meta name="description" content="([^"]+)">'),('H1',r'<h1[^>]*>(.+?)</h1>')]:
  matched=re.search(pattern,raw,re.DOTALL)
  assert matched,(url,name)
  text=' '.join(unescape(re.sub('<[^>]*>',' ',matched[1])).casefold().split())
  assert text and text not in unique[name],(name,url,text)
  unique[name].add(text)
 edges[url]={urljoin(url,link.split('#')[0]) for link in read_doc(source).anchors if not link.startswith(('http:', 'https:', 'tel:'))}&paths.keys()
 assert 'index.html' not in ''.join(read_doc(source).canonical)
depths={BASE+'/':0}
pending=deque(depths)
while pending:
 here=pending.popleft()
 for url in edges[here]:
  if url in depths:continue
  depths[url]=depths[here]+1
  pending.append(url)
assert paths.keys()==depths.keys(),paths.keys()-depths.keys()
assert max(depths.values())<=3,[url for url,n in depths.items() if n>3]
print(f'{len(depths)} títulos, descripciones y H1 únicos. Todas las páginas a un máximo de {max(depths.values())} enlaces de la portada.')
for entry in urls:
 url,modified=entry[0].text,entry[1].text
 path=ROOT/url.removeprefix(BASE+'/')/'index.html'
 page=next(x for x in read_doc(path).schema[0]['@graph'] if x.get('@id')==url+'#page')
 assert modified==page['dateModified'],url
 if page['@type']=='Article':
  markup=path.read_text()
  assert f'<meta property="article:modified_time" content="{modified}">' in markup,url
  assert f'<time datetime="{modified}">' in markup,url
words=[sum(len(t.split()) for t in [a['intro'],*[p for h,p in a['sections']],*a['check'],FAQ[a['slug']][1],DECISIONS[a['slug']][1]]) for a in ARTICLES]
print(f'{len(files)} páginas; {len(article_files)} guías sanitarias y {len(pools.guides)} de piscinas y {len(masonry.guides)} de albañilería; {min(words)}–{max(words)} palabras propias por guía sanitaria, sin navegación ni galería.')
if errors:
 print('\n'.join(errors));sys.exit(1)
print(f'OK: rutas, anclas, canónicas, JSON-LD, H1, galería, contacto de WEC y {(len(article_files)+sum(len(site.guides) for site in sites.values())+len(ZONAS)+len(TRABAJOS)+1)*len(NOTICES)} avisos con WhatsApp del estudio.')
