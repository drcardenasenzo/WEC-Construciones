#!/usr/bin/env python3
"""Construye las páginas estáticas para GitHub Pages con Python 3.9+."""
import sys
import json
import re
from pathlib import Path
from html import escape as esc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'content'))
from articles import ARTICLES
from decisions import DECISIONS
from faq import FAQ
from related import RELATIONS
from search import SEARCH
from services import SERVICES
from components import C, PRICES, TRAVEL, money, icon, wa, estimate_link, header, footer, gallery, contact
from home import home, service_cards, SERVICE_PHOTOS

BASE = C['base_url'].rstrip('/') + '/'
BY = {a['slug']:a for a in ARTICLES}
PAGES = []
MODIFIED = '12 de diciembre de 2026'

def layout(path, title, description, body, kind='WebPage', article=None, topic='', image='pozos', crumbs=None):
    prefix = '../' * path.count('/')
    url = BASE + path
    is404 = path == '404/'
    if article:
        topic = article['title']
    photo = BASE + 'assets/' + image + '.webp'
    business = {'@type':'HomeAndConstructionBusiness','@id':BASE+'#business','name':C['brand'],
        'url':BASE,'telephone':'+'+C['phone'],'image':BASE+'assets/pozo-interior.webp',
        'logo':BASE+'assets/wec.webp','areaServed':['Ciudad Autónoma de Buenos Aires','Gran Buenos Aires','La Plata','Exaltación de la Cruz']}
    page = {'@type':kind,'@id':url+'#page','url':url,'name':title,'description':description,
        'inLanguage':'es-AR','publisher':{'@id':BASE+'#business'},'image':photo,'dateModified':C['modified_date']}
    graph = [business,page]
    if article:
        page.update({'headline':topic,'datePublished':C['publication_date'],'articleSection':article['category'],
            'author':{'@type':'Organization','name':C['brand'],'url':BASE},'mainEntityOfPage':url})
    if crumbs:
        parts = [('Inicio','')]+crumbs
        route = ''.join(f'<a href="{prefix}{p}">{esc(text)}</a><span aria-hidden="true">/</span>' for text,p in parts[:-1])
        body = f'<nav class="wrap breadcrumbs" aria-label="Ruta de navegación">{route}<span aria-current="page">{esc(parts[-1][0])}</span></nav>'+body
        graph.append({'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':i,'name':label,'item':BASE+p} for i,(label,p) in enumerate(parts,1)]})
    schema = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
    analytics = f"""<script>
    if(location.hostname===new URL('{BASE}').hostname){{
      window.dataLayer=window.dataLayer||[];
      window.gtag=function(){{dataLayer.push(arguments)}};
      gtag('js',new Date());
      gtag('config','{C['ga_id']}');
      gtag('config','{C['ads_id']}');
      window.wecConversion='{C['ads_conversion']}';
      const tag=document.createElement('script');
      tag.async=true;tag.src='https://www.googletagmanager.com/gtag/js?id={C['ga_id']}';
      document.head.append(tag);
    }}
    </script>"""
    doc = f"""<!doctype html>
<html lang="es-AR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="robots" content="noindex">' if is404 else ''}
<title>{esc(title)} | {'WEC' if article else C['brand']}</title>
<meta name="description" content="{esc(description)}"><link rel="canonical" href="{url}">
<meta name="theme-color" content="#ff6600">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:locale" content="es_AR"><meta property="og:site_name" content="{C['brand']}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{photo}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}assets/favicon.png">
<link rel="preload" href="{prefix}assets/fonts/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/poppins-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css?v=3">
<script type="application/ld+json">{schema}</script>
{analytics}
<script defer src="{prefix}assets/site.js?v=3"></script>
</head><body data-phone="{C['phone']}">
{header(prefix)}
<main id="contenido">{body}</main>
{footer(prefix,topic)}
</body></html>"""
    target = ROOT/path/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    doc = '\n'.join(line.rstrip() for line in doc.splitlines())+'\n'
    target.write_text(doc)
    if is404:
        (ROOT/'404.html').write_text(doc.replace('../',BASE))
    else:
        PAGES.append(path)

def cards(articles, prefix=''):
    return ''.join(f"""<a class="guide-card" href="{prefix}guias/{a['slug']}/">
        <span class="tag">{a['category']}</span><h3>{esc(SEARCH[a['slug']][0])}</h3>
        <p>{esc(SEARCH[a['slug']][1])}</p><span class="inline-link">Leer artículo</span></a>""" for a in articles)

def intro(title, desc):
    return f'<header class="page-intro"><h1>{esc(title)}</h1><p>{esc(desc)}</p></header>'

layout('', 'Pozos ciegos y biodigestores en Capital Federal y GBA',
    'Construcción, reparación y sellado de pozos ciegos, cámaras e instalación de biodigestores. Calculá la mano de obra y consultá por WhatsApp en CABA y provincia.',
    home(cards([ARTICLES[i] for i in (0,1,10)])))

layout('servicios/','Pozos, biodigestores y cámaras en CABA y GBA',
    'Obra nueva, reparación, sellado de pozos ciegos y conexiones sanitarias en Capital Federal y el Gran Buenos Aires. Consultá el alcance de cada trabajo.',
    f"""<div class="wrap">{intro('Nuestros servicios','Obras sanitarias en Capital Federal y el Gran Buenos Aires.')}{service_cards('../')}
    {contact('../')}</div>""",'CollectionPage',crumbs=[('Servicios','servicios/')])
for key,s in SERVICES.items():
    path='servicios/'+key+'/'
    items = ''.join(f'<article><h2>{esc(h)}</h2><p>{esc(p)}</p></article>' for h,p in s['items'])
    photo,alt,caption = SERVICE_PHOTOS[key]
    cta = estimate_link('../../') if key in ['pozos-ciegos','camaras-septicas'] else ''
    body = f"""<div class="wrap">
    <section class="service-intro"><div><p class="eyebrow">Capital Federal y Gran Buenos Aires</p>
      <h1>{s['title']}</h1><p>{s['intro']}</p><div class="actions">{wa('Consultar por WhatsApp',s['title'],'service')}{cta}</div>
      </div><img src="../../assets/{photo}.webp" alt="Ilustración de {alt.lower()}" width="720" height="450"></section>
    <section class="process-grid">{items}</section>
    {gallery('../../')}
    <section class="section"><div class="section-head"><h2>Guías relacionadas</h2></div>
    <div class="guide-grid four">{cards([BY[x] for x in s['slugs']],'../../')}</div></section>
    {contact('../../',s['title'])}</div>"""
    layout(path,s['title']+' en CABA y GBA',caption+' Consultanos por tu obra en CABA y GBA.',body,topic=s['title'],image=photo,
        crumbs=[('Servicios','servicios/'),(s['short'],path)])

cats = list(dict.fromkeys(a['category'] for a in ARTICLES))
filters = ''.join(f"""<button type="button" class="filter-button" data-category="{cat}" aria-pressed="{'true' if cat=='Todas' else 'false'}">{cat} <span>{sum(cat in ('Todas',a['category']) for a in ARTICLES)}</span></button>""" for cat in ['Todas']+cats)
allcards = ''.join(f"""<div class="filter-item" data-category="{a['category']}" data-search="{esc(' '.join([a['title'], a['intro'], *SEARCH[a['slug']]]))}">{cards([a],'../')}</div>""" for a in ARTICLES)
body = f"""<div class="wrap">
{intro('Guías de pozos ciegos y biodigestores','50 respuestas para tu vivienda en Capital Federal y el Gran Buenos Aires.')}
<section class="guide-library" aria-label="Biblioteca de guías">
    <div class="search-box">{icon('search')}<input type="search" aria-label="Buscá una pregunta" id="guide-search" placeholder="Buscá por problema, precio o tipo de obra" autocomplete="off"></div>
    <div class="filters" role="group" aria-label="Filtrar por tema">{filters}</div>
    <p class="result-count" aria-live="polite">50 artículos</p>
    <div class="guide-grid library-grid">{allcards}</div>
    <p class="empty-results" hidden>Probá con otra palabra o <a class="inline-link" href="#contacto">contanos tu caso</a>.</p>
</section>{contact('../')}</div>"""
layout('guias/','50 guías sobre pozos ciegos y biodigestores en Buenos Aires',
       'Respuestas sobre derrumbes, pozos que se llenan rápido, precios, obra nueva y biodigestores. Consultanos por tu casa en Capital Federal y el conurbano.',
       body,'CollectionPage',crumbs=[('Artículos','guias/')])

SOURCES = {
    'casa-sin-cloacas':[('Factibilidad técnica de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Factibilidad_tecnica')],
    'llego-cloaca-que-hacer-pozo':[('Conexiones de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Solicitar_conexion'),
        ('Trámites comerciales de ABSA','https://www.aguasbonaerenses.com.ar/usuarios/tramites-comerciales/')],
    'localizar-pozo-ciego':[('Planos domiciliarios de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Solicitar_Planos_Domiciliarios')]
}
for i in [0,7,8]:
    SOURCES[ARTICLES[i]['slug']]=[('Emergencias 911','https://www.argentina.gob.ar/seguridad/911emergencias'),
        ('Espacios confinados, SRT','https://www.argentina.gob.ar/node/122618')]

def price_example():
    well, chamber, pipe = PRICES['pozo']['4'], PRICES['camara']['grande'], PRICES['metro']['tierra']
    return f"""<section class="example"><h2>Ejemplo de mano de obra en efectivo</h2>
    <p>Un pozo de 4 m ({money(well)}), una cámara de 1 × 1 m ({money(chamber)}) y 3 metros de conexión sobre tierra ({money(3*pipe)}) suman <strong>{money(well+chamber+3*pipe)}</strong> antes del traslado.</p>
    <p>{'Valores de prueba. ' if PRICES['prueba'] else ''}Materiales aparte. El precio definitivo depende de la evaluación de la obra.</p>{estimate_link('../../','Calcular con mis medidas')}</section>"""

for i,a in enumerate(ARTICLES):
    slug, service = a['slug'], a['service']
    path = 'guias/'+slug+'/'
    title,desc,_ = SEARCH[slug]
    topics = [*a['sections'],DECISIONS[slug],FAQ[slug]]
    sections = ''.join(f'<section id="parte-{j}"><h2>{esc(h)}</h2><p>{esc(p)}</p></section>' for j,(h,p) in enumerate(topics,1))
    toc = ''.join(f'<a href="#parte-{j}">{esc(h)}</a>' for j,(h,p) in enumerate(topics,1))
    checks = ''.join('<li>'+esc(t)+'</li>' for t in a['check'])
    refs = SOURCES.get(slug,[])
    if a['category']=='Biodigestores':
        refs = [('Manual de instalación y mantenimiento de Rotoplas (PDF)','https://rotoplas.com.ar/rtp_resources/fichas-tecnicas/Manual-Biodigestor.pdf')]
    sources = ' · '.join(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>' for label,url in refs)
    related = cards([ARTICLES[n] for n in RELATIONS[i]],'../../')
    advice = 'Si hay personas en peligro, alejate y llamá al <a href="tel:911">911</a>. No esperes una respuesta por WhatsApp.' if i in [7,8] else ''
    link = estimate_link('../../','Calcular mano de obra','secondary') if service!='biodigestores' else ''
    photo = SERVICE_PHOTOS[service][0]
    body = f"""<div class="wrap">
    <header class="article-header"><p class="eyebrow">{esc(a['category'])}</p>
      <h1>{esc(a['title'])}</h1>
      <p class="meta">WEC Construcciones · {MODIFIED} · Capital Federal y GBA</p>
      <p class="article-lead">{esc(a['intro'])} {advice}</p>
    </header>
    <div class="article-layout">
      <article class="article-body">
        {price_example() if i==10 else ''}
        <details class="toc"><summary>En este artículo</summary><nav>{toc}</nav></details>
        {sections}
        <section class="article-checklist"><h2>Qué podés enviarnos para evaluar tu caso</h2>
          <ul>{checks}</ul>
          <div class="actions">{wa('Consultar por mi caso',a['title'],'article')}{link}</div>
        </section>
        {'<p class="reference-note">Para saber más · '+sources+'</p>' if sources else ''}
        <p class="reference-note">La orientación es general. Antes de definir una obra revisamos la instalación, el acceso, el suelo y los requisitos de tu zona.</p>
      </article>
      <aside class="article-aside">
        <div class="aside-card">
         <h2>¿Querés que veamos tu caso?</h2>
         <p>Contanos qué pasa y en qué barrio o localidad estás.</p>
         {wa('Hablar con WEC',a['title'],'aside')}{link}
         <a class="inline-link" href="../../servicios/{service}/">{SERVICES[service]['short']}</a>
        </div>
      </aside>
    </div>
    {gallery('../../')}
    <section class="section"><div class="section-head"><h2>También te puede servir</h2></div>
    <div class="guide-grid">{related}</div>
    <div class="actions"><a class="inline-link" href="../">Ver los 50 artículos</a></div></section>
    </div>"""
    layout(path,title,desc,body,'Article',a,image=photo,crumbs=[('Artículos','guias/'),(title,path)])

layout('trabajos/','Fotos de trabajos de pozos ciegos y cámaras',
    'Conocé obras anteriores de WEC Construcciones. Fotos de pozos ciegos, cámaras y conexiones. Consultá tu proyecto en CABA o el conurbano.',
    f"""<div class="wrap">{intro('Galería de obras','Ampliá las fotos para ver los detalles de las distintas etapas.')}
    {gallery('../')}{contact('../')}</div>""",'CollectionPage',image='pozo-interior',crumbs=[('Trabajos','trabajos/')])

zones = ''.join(f'<li><strong>{money(area["traslado"]) if area["traslado"] else "Sin adicional"}</strong><span>{", ".join(area["partidos"])}</span></li>' for area in PRICES['provincia'])
layout('zonas/','Zonas de atención en Capital Federal y Buenos Aires',
    'Consultá la cobertura y el traslado desde la zona de Moreno y José C. Paz para construir, reparar o sellar tu pozo e instalar biodigestores.',
    f"""<div class="wrap">{intro('Zonas de atención','Trabajamos en Capital Federal, el conurbano y alrededores. Confirmamos la cobertura de cada domicilio antes de coordinar la obra.')}
    <section class="info-body"><h2>Traslado estimado por obra</h2>
    <p>{'Valores de prueba. ' if PRICES['prueba'] else ''}La calculadora usa el partido de la obra para estimar el viaje desde la zona de Moreno y José C. Paz. El acceso y la dirección exacta pueden cambiar el importe.</p>
    <ul class="zones"><li><strong>{money(PRICES['capital'])}</strong>Capital Federal (CABA)</li>{zones}</ul>
    <p>Si tu localidad no aparece, no tenemos una tarifa de traslado para esa zona. Podés consultar la cobertura al <a href="tel:+{C['phone']}">{C['display_phone']}</a>.</p>
    </section>{contact('../','cobertura para mi localidad')}</div>""",crumbs=[('Zonas de atención','zonas/')])

terms=(ROOT/'templates/home-original.txt').read_text()
def original_clause(number):
    source=terms[terms.index('<section id="terms"'):]
    part=re.search(fr'<h3[^>]*>{number}\. [^<]*</h3>(.*?)(?=<h3|<p class="mt-8)',source,re.S)[1]
    return re.sub(r' class="[^"]+"','',part.strip())

info = f"""<div class="wrap">{intro('Servicio y privacidad','Términos y condiciones de WEC Construcciones · '+MODIFIED)}
    <div class="article-body info-body">
    <h2>Alcance del servicio</h2>
    <p>WEC Construcciones es una empresa familiar de Enzo Javier Cárdenas, CUIT 20-44055102-6. Trabajamos en Capital Federal, el conurbano y alrededores. La disponibilidad depende de la ubicación y del trabajo. La coordinación de un contrato puede llevar hasta 10 días hábiles.</p>
    <h2>Presupuesto y pago</h2>
    <p>{'Los valores publicados en la calculadora son de prueba. ' if PRICES['prueba'] else ''}La estimación es provisoria y está sujeta a evaluación de la obra. Incluye la mano de obra seleccionada y el traslado indicado en pesos argentinos. Los materiales se abonan aparte. El cliente coordina la compra para el inicio de la obra. Volquetes, retiro de tierra y reposición de pisos se acuerdan expresamente.</p>
    <p>El pago en efectivo se divide en un 50 % al comenzar y un 50 % al terminar. Para obras habituales de pozo ciego estimamos hasta cinco días hábiles de ejecución, según el terreno, el acceso y las condiciones del trabajo. El presupuesto definitivo especifica tareas, materiales, plazos y garantías.</p>
    <h2 id="garantia">Garantía y responsabilidad</h2>{original_clause(4)}
    <h2>Imágenes</h2><p>Las imágenes de portada y servicios se generaron con inteligencia artificial con fines ilustrativos. La galería de trabajos realizados muestra fotos reales de WEC. Su reproducción requiere autorización.</p>
    <h2>Consultas por WhatsApp</h2>
    <p>Los datos del formulario se usan en tu navegador para preparar la consulta. Al continuar, se abre WhatsApp con el texto que podés revisar antes de enviar. El sitio no guarda tus respuestas en una base de datos propia. WhatsApp aplica sus condiciones y su política de privacidad.</p>
    <h2>Medición del sitio</h2>
    <p>Usamos Google Analytics y Google Ads para medir visitas y clics. Nuestros eventos de contacto no incluyen el texto, el nombre ni la ubicación indicada. Un clic no acredita el envío de un mensaje ni la contratación del servicio.</p>
    <h2>Contenido de las guías</h2>
    <p>El sistema, el terreno, las instrucciones del fabricante y los requisitos de cada lugar deben verificarse antes de ejecutar una obra.</p>
    <h2>Ley aplicable y jurisdicción</h2>{original_clause(7)}
    <h2>Contacto</h2><p>Para cualquier consulta sobre el servicio o tus datos, comunicate al <a href="tel:+{C['phone']}">{C['display_phone']}</a>.</p></div></div>"""
layout('informacion/','Términos de servicio y privacidad','Alcance de las estimaciones, materiales, garantía, condiciones de pago y privacidad de WEC Construcciones.',info,crumbs=[('Información','informacion/')])
layout('404/','Página no encontrada','Buscá la guía que necesitás.',f'<section class="page-intro wrap"><h1>Página no encontrada</h1><a class="button primary" href="{BASE}guias/">Explorar las guías</a></section>')

urls = ''.join(f'<url><loc>{BASE+p}</loc><lastmod>{C["modified_date"]}</lastmod></url>\n' for p in PAGES)
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
editorial = [{'url':'guias/'+a['slug']+'/','intencion':a['title'],'grupo':a['category'],'servicio':a['service'],
              'relacionados':[ARTICLES[i]['slug'] for i in RELATIONS[j]]} for j,a in enumerate(ARTICLES)]
(ROOT/'content/editorial-map.json').write_text(json.dumps(editorial,ensure_ascii=False,indent=2)+'\n')
print(f'{len(PAGES)} páginas indexables, {len(ARTICLES)} artículos. Base {BASE}')
