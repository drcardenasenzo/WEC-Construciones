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
from components import guide_links, date_label, price_month, pipe_rate, C, PRICES, price_sources, icon, wa, estimate_link, header, footer, gallery, contact, reading_image
from estudio import carousel, contact_card
from home import home, service_cards, SERVICE_PHOTOS
import piscinas, albanileria, zonas, presupuesto_piscina, oficios

SITES = {s.path:s for s in (piscinas.site, albanileria.site)}

BASE = C['base_url'].rstrip('/') + '/'
BY = {a['slug']:a for a in ARTICLES}
PAGES = {}
COVERS = json.loads((ROOT/'content/covers.json').read_text())
COUNT = len(ARTICLES)

def review_date(article):
    return article.get('modified') or max(article.get('published') or C['publication_date'], C['modified_date'])

def layout(path, title, description, body, kind='WebPage', article=None, topic='', image='pozos', crumbs=None, guides=None, *,
           service=None, scope=None, listing=None, local=False, with_ads=False,
           modified_on=None, alt=None, theme=None, directory=False, search_title=None):
    prefix = '../' * path.count('/')
    url = BASE + path
    site = SITES.get(theme or path.partition('/')[0])
    is404 = path == '404/'
    modified = review_date(article) if article else modified_on or C['page_modified'].get(path, C['modified_date'])
    section_attr = ''
    if article:
        topic = article['title']
        subject = site.label if site else {
            'Biodigestores': 'Biodigestor', 'Cámaras sépticas': 'Cámara séptica',
            'Sistemas sanitarios': 'Obra sanitaria',
        }.get(article['category'], 'Pozo ciego')
        if article['slug'] == 'camara-inspeccion-cloacal-rota':
            subject = 'Cámara de inspección'
        section_attr = f' data-section="{esc(subject)}"'
    photo = BASE + 'assets/' + image + '.webp'
    business = {'@type':'Organization','@id':BASE+'#business','name':C['brand'],
        'url':BASE,'image':BASE+'assets/pozo-interior.webp',
        'logo':BASE+'assets/wec.webp','areaServed':['Ciudad Autónoma de Buenos Aires','Gran Buenos Aires','La Plata','Exaltación de la Cruz']}
    page = {'@type':kind,'@id':url+'#page','url':url,'name':title,'description':description,
        'inLanguage':'es-AR','publisher':{'@id':BASE+'#business'},'image':photo,'dateModified':modified}
    graph = [business,page]
    extra = ''
    study_assets = ''
    if site:
        business.update(image=BASE+'assets/'+site.path+'/'+site.cover+'.webp')
        if path == site.path+'/':
            graph.append({'@type':'Service','@id':url+'#servicio','name':title,'url':url,
                          'serviceType':site.service,
                          'provider':{'@id':BASE+'#business'},'areaServed':business['areaServed']})
        extra = f'<meta property="og:image:alt" content="{esc(site.photos[image.split("/")[-1]][2])}">'
    if not path:
        graph.append({'@type':'WebSite','@id':BASE+'#website','url':BASE,'name':C['brand'],'inLanguage':'es-AR',
                      'publisher':{'@id':BASE+'#business'}})
    page['isPartOf']={'@id':BASE+'#website'}
    if service:
        area=business['areaServed']
        if scope:
            area={'@type':'AdministrativeArea', 'name':'Ciudad Autónoma de Buenos Aires' if scope=='Capital Federal' else 'Partido de '+scope,
                  'containedInPlace':{'@type':'Country','name':'Argentina'} if scope=='Capital Federal' else {'@type':'State','name':'Buenos Aires, Argentina'}}
            page['spatialCoverage']=area
        page['mainEntity']={'@id':url+'#servicio'}
        graph.append({'@type':'Service','@id':url+'#servicio','name':title,'url':url,'image':photo,
                      'serviceType':service,'description':description,
                      'provider':{'@id':BASE+'#business'},'areaServed':area})
    if listing is not None:
        page['mainEntity']={'@type':'ItemList','numberOfItems':len(listing),
                            'itemListElement':[{'@type':'ListItem','position':i,'name':name,'url':BASE+route}
                                               for i,(name,route) in enumerate(listing,1)]}
    if guides is not None:
        page['mainEntity'] = {'@type':'ItemList','numberOfItems':len(guides),
            'itemListElement':[{'@type':'ListItem','position':n,'name':a['title'] if site else SEARCH[a['slug']][0],
                                'url':url+a['slug']+'/'} for n,a in enumerate(guides,1)]}
    if article or with_ads:
        study_assets = f'''
<link rel="stylesheet" href="{prefix}assets/estudio/avisos.css?v=2">
<script defer src="{prefix}assets/estudio/avisos.js?v=3"></script>'''
    if article:
        cover = article if site else COVERS[article['slug']]
        published = article['published'] or C['publication_date']
        keywords = [cover['keyword'], site.service if site else SERVICES[article['service']]['short'], 'Capital Federal', 'Gran Buenos Aires']
        if site:
            keywords.append('Provincia de Buenos Aires')
        width, height = site.photos[article['photo']][:2] if site else (656,368)
        page.update({'keywords':keywords,'thumbnailUrl':photo, 'spatialCoverage':[{'@type':'Place','name':area} for area in ['Capital Federal','Gran Buenos Aires']]})
        extra = f'''<meta name="author" content="{C['brand']}">
<meta name="robots" content="max-image-preview:large">
<meta property="article:tag" content="{esc(cover['keyword'])}">
<meta property="article:section" content="{esc(article['category'])}">
<meta property="article:published_time" content="{published}">
<meta property="article:modified_time" content="{modified}">
<meta property="og:image:width" content="{width}"><meta property="og:image:height" content="{height}">
<meta property="og:image:alt" content="{esc(cover['alt'])}">
<meta name="twitter:image" content="{photo}">
<meta name="twitter:image:alt" content="{esc(cover['alt'])}">'''
        page.update({'headline':topic,'datePublished':published,'articleSection':article['category'],
            'author':{'@type':'Organization','name':C['brand'],'url':BASE},'mainEntityOfPage':url})
    elif not is404:
        if alt:
            extra=f'<meta property="og:image:alt" content="{esc(alt)}">'
        extra+=f'<meta name="robots" content="max-image-preview:large"><meta name="twitter:image" content="{photo}">'
    if crumbs:
        parts = ([(site.label,site.path+'/')] if site and not local else [('Inicio','')])+crumbs
        route = ''.join(f'<a href="{prefix}{p}">{esc(text)}</a><span aria-hidden="true">/</span>' for text,p in parts[:-1])
        body = f'<nav class="wrap breadcrumbs" aria-label="Ruta de navegación">{route}<span aria-current="page">{esc(parts[-1][0])}</span></nav>'+body
        graph.append({'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':i,'name':label,'item':BASE+p} for i,(label,p) in enumerate(parts,1)]})
    if site:
        study_assets += f'''
<link rel="stylesheet" href="{prefix}assets/especialidad.css?v=3">
<link rel="stylesheet" href="{prefix}assets/{site.path}/{site.path}.css?v=5">'''
    if site and path == site.path+'/':
        study_assets += f'''
<script defer src="{prefix}assets/{site.path}/{site.path}.js?v=8"></script>'''
    if local or directory:
        study_assets += f'\n<link rel="stylesheet" href="{prefix}assets/zonas.css?v=2">'
    if local or (directory and with_ads):
        study_assets += f'\n<script defer src="{prefix}assets/zonas.js?v=4"></script>'
    if path==presupuesto_piscina.PATH:
        study_assets += f'''
<link rel="stylesheet" href="{prefix}assets/piscinas/calculadora.css?v=2">
<script defer src="{prefix}assets/piscinas/calculadora.js?v=4"></script>'''
    schema = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</','<\\/')
    analytics = f"""<script>
    if(location.hostname===new URL('{BASE}').hostname){{
      window.dataLayer=window.dataLayer||[];
      window.gtag=function(){{dataLayer.push(arguments)}};
      gtag('js',new Date());
      gtag('config','{C['ga_id']}');
      gtag('config','{C['ads_id']}');
      window.wecConversion='{C['ads_conversion']}';
      // La cola registra desde el inicio. El contenido y los controles cargan primero.
      let loaded=false;
      function loadTag(){{
        if(loaded)return;
        loaded=true;
        const tag=document.createElement('script');
        tag.async=true;tag.fetchPriority='low';
        tag.src='https://www.googletagmanager.com/gtag/js?id={C['ga_id']}';
        document.head.append(tag);
      }}
      window.addEventListener('load',()=>{{
        if(window.requestIdleCallback) requestIdleCallback(loadTag,{{timeout:1000}});
        else loadTag();
      }},{{once:true}});
      for(const type of ['pointerdown','keydown','pagehide']){{
        window.addEventListener(type,loadTag,{{once:true,passive:true}});
      }}
      setTimeout(loadTag,2500);
    }}
    </script>"""
    if site:
        page_footer = site.footer(prefix, topic, article['ask'] if article else None)
    else:
        page_footer = footer(prefix, topic, cover['example'] if article else None)
    doc = f"""<!doctype html>
<html lang="es-AR"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="robots" content="noindex">' if is404 else ''}
<title>{esc(search_title or title)} | {'WEC' if article or with_ads or service or len(title)>40 else C['brand']}</title>
<meta name="description" content="{esc(description)}"><link rel="canonical" href="{url}">
<meta name="format-detection" content="telephone=no">
<meta name="theme-color" content="{site.color if site else '#ff6600'}">
<meta property="og:type" content="{'article' if article else 'website'}">
<meta property="og:locale" content="es_AR"><meta property="og:site_name" content="{C['brand']}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{photo}">
<meta name="twitter:card" content="summary_large_image">
{extra}
<noscript><style>.needs-js{{display:none!important}}</style></noscript>
<link rel="icon" href="{prefix}assets/{site.favicon if site else 'favicon'}.png">
<link rel="preload" href="{prefix}assets/fonts/montserrat.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{prefix}assets/fonts/poppins-700.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/site.css?v=12">
<script defer src="{prefix}assets/ticket.js?v=1"></script>{study_assets}
<script type="application/ld+json">{schema}</script>
{analytics}
<script defer src="{prefix}assets/site.js?v=17"></script>
</head><body{section_attr}>
{site.header(prefix, topic) if site else header(prefix, topic)}
<main id="contenido">{body}</main>
{page_footer}
<dialog id="wec-picker" aria-labelledby="picker-title">
  <header><h2 id="picker-title">Elegí una opción</h2>
    <button type="button" class="close" aria-label="Volver sin cambiar">{icon('close')}</button>
  </header>
  <input type="search" class="picker-search" role="combobox" aria-expanded="true" aria-autocomplete="list" autocomplete="off" autocapitalize="none" spellcheck="false" enterkeyhint="go" aria-label="Buscar" aria-controls="picker-list">
  <div id="picker-list" role="listbox" aria-labelledby="picker-title" tabindex="0"></div>
  <div class="picker-empty" hidden><p role="status">No encontramos coincidencias. Probá con otra palabra.</p>
    <button type="button" class="picker-other" hidden>Consultar por otro partido</button>
  </div>
</dialog>
</body></html>"""
    target = ROOT/path/'index.html'
    target.parent.mkdir(parents=True,exist_ok=True)
    doc = '\n'.join(line.rstrip() for line in doc.splitlines())+'\n'
    target.write_text(doc)
    if is404:
        (ROOT/'404.html').write_text(doc.replace('../',BASE))
    else:
        PAGES[path] = modified

def cover_img(slug, prefix, main=False):
    src = prefix+'assets/guias/'+slug
    alt = esc(COVERS[slug]['alt'])
    priority = 'fetchpriority="high"' if main else 'loading="lazy" decoding="async"'
    sizes = '(max-width: 960px) min(90vw, 720px), 560px' if main else '(max-width: 700px) 90vw, 385px'
    fallback=f'<img src="{src}.webp" srcset="{src}-sm.webp 400w, {src}.webp 656w" sizes="{sizes}" width="656" height="368" alt="{alt}" {priority}>'
    return reading_image(prefix,'guias/'+slug,656,sizes,fallback)

def cards(articles, prefix='',heading='h3'):
    return ''.join(f"""<a class="guide-card" href="{prefix}guias/{a['slug']}/">
        <span class="card-image">{cover_img(a['slug'],prefix)}</span>
        <span class="tag">{a['category']}</span><{heading}>{esc(SEARCH[a['slug']][0])}</{heading}>
        <p>{esc(SEARCH[a['slug']][1])}</p><span class="inline-link">Leer artículo</span></a>""" for a in articles)

def intro(title, desc):
    return f'<header class="page-intro"><h1>{esc(title)}</h1><p>{esc(desc)}</p></header>'

layout('', 'Pozos ciegos y biodigestores en Capital Federal y GBA',
    'Construcción, reparación y sellado de pozos ciegos, cámaras e instalación de biodigestores. Calculá la mano de obra y consultá por WhatsApp en CABA y provincia.',
    home(cards([ARTICLES[i] for i in (0,1,10)]), COUNT), topic='Pozos ciegos y biodigestores')

layout('servicios/','Pozos, biodigestores y cámaras en CABA y GBA',
    'Obra nueva, reparación, sellado de pozos ciegos y conexiones sanitarias en Capital Federal y el Gran Buenos Aires. Consultá el alcance de cada trabajo.',
    f"""<div class="wrap">{intro('Nuestros servicios','Obras sanitarias en Capital Federal y el Gran Buenos Aires.')}{service_cards('../')}
    <section class="work-extension"><h2>Conexiones y desagües</h2>{oficios.menu('s','../')}</section>
    <p class="custom-quote">Más servicios de WEC · <a class="inline-link" href="../piscinas/">Reparación de piscinas</a> · <a class="inline-link" href="../albanileria/">Albañilería general</a></p>
    {contact('../')}</div>""",'CollectionPage',crumbs=[('Servicios','servicios/')],directory=True,
    listing=[(s['short'],'servicios/'+key+'/') for key,s in SERVICES.items()]+oficios.service_list('s'))
for key,s in SERVICES.items():
    path='servicios/'+key+'/'
    items = ''.join(f'<article><h2>{esc(h)}</h2><p>{esc(p)}</p></article>' for h,p in s['items'])
    photo,alt,caption = SERVICE_PHOTOS[key]
    preset = {'biodigestores':'biodigestor','camaras-septicas':'camara'}.get(key)
    cta = estimate_link('../../',preset=preset) if key!='evaluacion-de-pozos' else ''
    body = f"""<div class="wrap">
    <section class="service-intro"><div><p class="eyebrow">Capital Federal y Gran Buenos Aires</p>
      <h1>{s['title']}</h1><p>{s['intro']}</p><div class="actions">{wa('Consultar por WhatsApp',s['title'],'service')}{cta}</div>
      </div><img src="../../assets/{photo}.webp" alt="Ilustración de {alt.lower()}" width="720" height="450"></section>
    <section class="process-grid">{items}</section>
    {gallery('../../')}
    <section class="section"><div class="section-head"><h2>Guías relacionadas</h2></div>
    <div class="guide-grid four">{cards([BY[x] for x in s['slugs']],'../../')}</div></section>
    {contact('../../',s['title'],preset=preset,estimate=key!='evaluacion-de-pozos')}</div>"""
    layout(path,s['title']+' en CABA y GBA',caption+' Consultanos por tu obra en CABA y GBA.',body,topic=s['title'],image=photo,service=s['title'],alt='Ilustración de '+alt.lower(),
        crumbs=[('Servicios','servicios/'),(s['short'],path)])

cats = list(dict.fromkeys(a['category'] for a in ARTICLES))
filters = ''.join(f"""<button type="button" class="filter-button" data-category="{cat}" aria-pressed="{'true' if cat=='Todas' else 'false'}">{cat} <span>{sum(cat in ('Todas',a['category']) for a in ARTICLES)}</span></button>""" for cat in ['Todas']+cats)
# Frases coloquiales del buscador interno. No se imprimen como texto editorial.
ALIASES={
    'cuanto-cuesta-pozo-ciego':'cuánto sale hacer un pozo ciego|precio mano de obra pozo ciego|cuánto sale el metro de pozo de baño',
    'profundidad-pozo-ciego':'medidas pozo ciego|qué diámetro tiene un pozo ciego|pozo para cuatro personas',
    'pozo-nuevo-y-anulacion-del-anterior':'hacer otro pozo y tapar el viejo|cerrar el pozo viejo y hacer uno nuevo|reemplazo de pozo ciego',
    'cambio-cano-camara-pozo-ciego':'se rompió el caño del pozo|cambiar caño del pozo ciego|caño roto entre cámara y pozo',
    'tanque-para-pozo-ciego':'tanques para pozo ciego|pozo ciego prefabricado|pozo ciego plástico',
    'pozo-ciego-debajo-de-la-casa':'pozo bajo la casa|pozo adentro de la casa|mudar pozo ciego',
    'pozo-ciego-sin-camara-septica':'poner cámara séptica a pozo existente|mi baño va directo al pozo',
    'ventilacion-pozo-ciego':'la cámara séptica lleva ventilación|burbujea la rejilla|caño de ventilación del pozo',
    'pileta-cerca-pozo-ciego':'pozo abajo de la pileta|pozo debajo de la piscina',
    'camara-lodos-biodigestor':'caja de lodos para biodigestor|cámara de barros',
    'biodigestor-levantado':'biodigestor flota|el tanque se levantó',
    'precio-pozo-ciego-y-camara-septica':'presupuesto pozo y cámara|cuánto sale pozo y cámara juntos',
}

def library_card(a):
    slug = a['slug']
    headings = [h for h,_ in a['sections']]
    query = COVERS[slug]['keyword']
    terms = ' '.join([a['title'], re.sub(r'\{\w+\}', '', a['intro']), query, *SEARCH[slug], *headings])
    extra=f' data-aliases="{esc(ALIASES[slug])}"' if slug in ALIASES else ''
    return f'<div class="filter-item" data-category="{a["category"]}" data-query="{esc(query)}"{extra} data-search="{esc(terms)}">{cards([a],"../","h2")}</div>'

# Intercalar dudas frecuentes de distintos servicios sin alterar los índices editoriales.
featured = ['pozo-ciego-se-llena-rapido','pozo-ciego-desmoronado','cuanto-cuesta-pozo-ciego',
            'camara-septica-pvc-o-cemento','capacidad-biodigestor-vivienda','precio-camara-septica',
            'camara-septica-llena','pozo-ciego-para-bano','anular-pozo-ciego',
            'pozo-ciego-sin-camara-septica','biodigestor-aguas-grises','precio-desagote-pozo-ciego']
library_guides = [BY[slug] for slug in dict.fromkeys([*featured, *BY])]
allcards = ''.join(library_card(a) for a in library_guides)
body = f"""<div class="wrap">
{intro('Guías de pozos ciegos, cámaras sépticas y biodigestores',f'{COUNT} respuestas para tu vivienda en Capital Federal, el conurbano bonaerense y alrededores.')}
<section class="guide-library" aria-label="Biblioteca de guías">
    <div class="search-box">{icon('search')}<input type="search" aria-label="Buscá una pregunta" id="guide-search" placeholder="Buscá por problema, precio o tipo de obra" autocomplete="off"></div>
    <div class="filters" role="group" aria-label="Filtrar por tema">{filters}</div>
    <p class="result-count" aria-live="polite">{COUNT} artículos</p>
    <div class="guide-grid library-grid">{allcards}</div>
    <p class="empty-results" hidden>Probá con otra palabra o <a class="inline-link" href="#contacto">contanos tu caso</a>.</p>
</section>{contact('../')}</div>"""
layout('guias/','Guías sobre pozos ciegos, cámaras sépticas y biodigestores',
       'Consultas sobre derrumbes, pozos llenos, cámaras sépticas, precios y biodigestores. Consultanos por tu casa en Capital Federal y el conurbano.',
       body,'CollectionPage',crumbs=[('Artículos','guias/')],guides=library_guides)

SOURCES = {
    'casa-sin-cloacas':[('Factibilidad técnica de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Factibilidad_tecnica')],
    'llego-cloaca-que-hacer-pozo':[('Conexiones de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Solicitar_conexion'),
        ('Trámites comerciales de ABSA','https://www.aguasbonaerenses.com.ar/usuarios/tramites-comerciales/')],
    'localizar-pozo-ciego':[('Planos domiciliarios de AySA','https://www.aysa.com.ar/portal/no-follow/tramites/Solicitar_Planos_Domiciliarios')]
}

def references(slugs, label, url):
    for slug in slugs.split():
        assert slug in BY, slug
        SOURCES.setdefault(slug, []).append((label, url))

references('pozo-ciego-desmoronado piso-hundido-cerca-pozo tapa-pozo-ciego-rota biodigestor-mal-olor construir-sobre-pozo-ciego pozo-antiguo-durante-obra olor-pozo-ciego-patio ventilacion-pozo-ciego pozo-ciego-debajo-de-la-casa',
    'Emergencias 911', 'https://www.argentina.gob.ar/seguridad/911emergencias')
references('pozo-ciego-desmoronado pozo-antiguo-durante-obra anular-pozo-ciego olor-pozo-ciego-patio localizar-pozo-ciego camara-inspeccion-cloacal-rota ventilacion-pozo-ciego camara-lodos-biodigestor pozo-ciego-debajo-de-la-casa',
    'Espacios confinados, SRT (PDF)', 'https://www.argentina.gob.ar/sites/default/files/ft_espacios_confinados_ago2021.pdf')
references('piso-hundido-cerca-pozo tapa-pozo-ciego-rota construir-sobre-pozo-ciego pozo-ciego-sin-acceso-maquina reparar-o-hacer-pozo-nuevo pozo-ciego-aros-o-ladrillos pileta-cerca-pozo-ciego',
    'Prevención en obra, SRT', 'https://www.argentina.gob.ar/srt/prevencion/programas/construccion')
references('productos-limpieza-biodigestor reactivador-pozo-ciego', 'Centro Nacional de Intoxicaciones', 'https://www.argentina.gob.ar/node/145981')
references('pozo-ciego-rebalsa-cuando-llueve', 'Recomendaciones ante inundaciones', 'https://www.argentina.gob.ar/sinagir/riesgos-frecuentes/inundacion/que-hacer')
references('pozo-ciego-rebalsa-cuando-llueve cada-cuanto-desagotar-pozo-ciego napa-alta-pozo-biodigestor biodigestor-rebalsa biodigestor-levantado',
    'Sistemas sépticos e inundaciones, EPA (inglés)', 'https://www.epa.gov/ground-water-and-drinking-water/septic-systems-what-do-after-flood')
references('reactivador-pozo-ciego pozo-ciego-no-absorbe', 'Aditivos para sistemas sépticos, EPA (PDF en inglés)',
    'https://www.epa.gov/system/files/documents/2024-09/septictankadditivesfactsheet.pdf')
references('pozo-ciego-se-llena-rapido pozo-se-llena-despues-del-desagote pozo-ciego-no-absorbe pozo-ciego-o-caneria-tapada vuelve-agua-inodoro-pozo-ciego olor-pozo-ciego-patio camara-septica-llena raices-canerias-pozo-ciego biodigestor-mal-olor',
    'Fallas en sistemas sépticos, EPA (inglés)', 'https://www.epa.gov/septic/resolving-septic-system-malfunctions')
references('''pozo-ciego-sin-camara-septica casa-sin-cloacas llego-cloaca-que-hacer-pozo pozo-ciego-para-bano anular-pozo-ciego comprar-casa-pozo-ciego camara-inspeccion-camara-septica
    pozo-nuevo-y-anulacion-del-anterior pozo-ciego-debajo-de-la-casa tanque-para-pozo-ciego''',
    'Conexión a la red cloacal, AySA (PDF)', 'https://www.aysa.com.ar/media-library/usuarios/informacion_util/datos_utiles_para_el_usuario/la_red_de_desagues_cloacales.pdf')
references('llego-cloaca-que-hacer-pozo casa-sin-cloacas', 'Marco regulatorio, art. 10', 'https://www.argentina.gob.ar/normativa/nacional/norma-125875/actualizacion')
references('tanque-para-pozo-ciego', 'Depósito estanco y cámara séptica, municipio de Dover (en inglés)',
    'https://www.dover.gov.uk/Environment/Environmental-Protection/Drainage--Sewers/Septic-Tanks-and-Cesspools.aspx')
references('biodigestor-debajo-entrada-autos pileta-cerca-pozo-ciego', 'Cuidado de la zona de infiltración, EPA (inglés)', 'https://www.epa.gov/septic/how-care-your-septic-system')
references('capacidad-biodigestor-vivienda', 'Tabla de capacidades de Rotoplas Argentina', 'https://rotoplas.com.ar/catalogo/biodigestor-autolimpiable/')
references('''pozo-ciego-sin-camara-septica precio-pozo-ciego-y-camara-septica ventilacion-pozo-ciego pozo-ciego-compartido-dos-casas
    pileta-cerca-pozo-ciego biodigestor-aguas-grises profundidad-pozo-ciego ubicacion-pozo-ciego-terreno camara-septica-y-pozo-diferencias
    pozo-ciego-pozo-absorbente-pozo-negro terreno-no-absorbe-efluentes napa-alta-pozo-biodigestor
    pozo-ciego-para-bano camara-septica-pvc-o-cemento precio-camara-septica camara-septica-llena
    pozo-ciego-no-absorbe camara-inspeccion-camara-septica casa-sin-cloacas biodigestor-o-camara-septica
    cada-cuanto-desagotar-pozo-ciego agregar-bano-pozo-ciego reemplazar-pozo-por-biodigestor
    camara-inspeccion-cloacal-rota lecho-nitrificante-o-pozo-absorbente pozo-ciego-aros-o-ladrillos cuanto-cuesta-pozo-ciego
    salida-efluente-biodigestor separar-pluviales-pozo-ciego materiales-pozo-ciego como-funciona-biodigestor-domiciliario
    cambio-cano-camara-pozo-ciego tanque-para-pozo-ciego pozo-nuevo-y-anulacion-del-anterior pozo-ciego-debajo-de-la-casa''',
    'Guía de instalaciones sanitarias domiciliarias (PDF)', 'https://www.argentina.gob.ar/sites/default/files/if-2023-141050544-apn-dnapysmop-guia.pdf')

references('cuanto-cuesta-pozo-ciego precio-camara-septica precio-instalacion-biodigestor precio-pozo-ciego-y-camara-septica pozo-nuevo-y-anulacion-del-anterior', *PRICES['fuentes']['sanitarios'])

references('pozo-de-bombeo-cloacal', 'AySA, instalación de pozo de bombeo cloacal (PDF, p. 104)',
    'https://www.aysa.com.ar/media-library/usuarios/tramites_online/Guia_para_ejecucion_de_instalaciones_sanitarias_domiciliarias.pdf#page=104')
references('pozo-de-bombeo-cloacal', 'Resolución 641/2023, guía de instalaciones, apartado 3.14.2',
    'https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-641-2023-396748/texto')
references('trampa-de-grasa-biodigestor', 'Rotoplas Argentina, conexión de la pileta de cocina (PDF, p. 7)',
    'https://rotoplas.com.ar/rtp_resources/fichas-tecnicas/Manual-Biodigestor-A5.pdf#page=7')

references('capacidad-camara-septica', 'Guía de instalaciones sanitarias, dimensionamiento de cámaras sépticas (PDF, p. 170)',
    'https://www.argentina.gob.ar/sites/default/files/if-2023-141050544-apn-dnapysmop-guia.pdf#page=170')
references('biodigestor-aguas-grises', 'Rotoplas Argentina, tratamiento de aguas residuales',
    'https://rotoplas.com.ar/atiende-el-tratamiento-de-aguas-residuales-con-biodigestores/')
references('camara-lodos-biodigestor', 'Rotoplas Argentina, cámara de extracción (PDF, p. 13)',
    'https://rotoplas.com.ar/rtp_resources/fichas-tecnicas/Manual-Biodigestor-A5.pdf#page=13')
references('precio-desagote-pozo-ciego', 'Servidos, relevamiento de desagotes en CABA y GBA',
    'https://servidos.ar/blog/cuanto-cuesta-desagote-pozo-ciego-buenos-aires')
references('precio-desagote-pozo-ciego', 'Todo Resuelto, alcance de un viaje',
    'https://todoresuelto.com/blog/cuanto-cuesta-desagote-pozo-ciego-buenos-aires')
references('pozo-ciego-compartido-dos-casas ventilacion-pozo-ciego cambio-cano-camara-pozo-ciego', 'Fallas en sistemas sépticos, EPA (inglés)',
    'https://www.epa.gov/septic/resolving-septic-system-malfunctions')

def money(n):
    return f'${n:,}'.replace(',', '.')

def example_prices():
    # Estos casos usan un diámetro explícito de 1,20 m y una obra sin traslado en Moreno.
    from math import floor, pi
    prices = PRICES['pozo']
    def well_at(depth):
        volume = pi * (1.2 / 2) ** 2 * depth
        extra = prices['base'] * max(0, volume / prices['volumen'] - 1)
        return prices['base'] + floor(extra / prices['paso'] + 0.5) * prices['paso']
    well = well_at(4)
    base = well + PRICES['camara']['septica']
    pipes = 3 * pipe_rate('tierra') + 2 * pipe_rate('cemento')
    return dict(mes_precios=price_month(), ejemplo_pozo=money(well), ejemplo_seis=money(well_at(6)),
                ejemplo_tierra=money(well + 5 * pipe_rate('tierra')), ejemplo_reuso=money(well + pipes),
                ejemplo_base=money(base), ejemplo_conexion=money(base + pipes))

def paragraph(body, slug):
    if '{' in body:
        body=body.format(**example_prices())
    html = guide_links(body, slug, BY)
    return html.replace('al 911', 'al <a href="tel:911">911</a>').replace('0800 333 0160', '<a href="tel:08003330160">0800 333 0160</a>')

def article_actions(a, placement):
    cover = COVERS[a['slug']]
    chat = wa(cover['cta'] if placement == 'intro' else 'Consultar por WhatsApp', a['title'], placement)
    if a['slug']=='pozo-nuevo-y-anulacion-del-anterior':
        return chat + estimate_link('../../','Estimar solo la obra nueva','secondary')
    if a['slug']=='cambio-cano-camara-pozo-ciego':
        return chat + estimate_link('../../','Estimar cañería nueva','secondary',preset='tendido')
    if a['slug'] in ('tanque-para-pozo-ciego','pozo-ciego-debajo-de-la-casa'):
        return chat
    if a['slug']=='precio-pozo-ciego-y-camara-septica':
        return chat + estimate_link('../../','Estimar pozo y cámara','secondary',preset='pozo-y-camara')
    if a['slug'] in ('precio-instalacion-biodigestor','precio-camara-septica','pozo-ciego-sin-camara-septica','capacidad-camara-septica'):
        return chat + estimate_link('../../','Estimar instalación','secondary',preset='biodigestor' if a['service']=='biodigestores' else 'camara')
    if a['service']=='biodigestores' or a['slug'] in (
        'cada-cuanto-desagotar-pozo-ciego','camara-inspeccion-cloacal-rota','pozo-de-bombeo-cloacal',
        'precio-desagote-pozo-ciego','ventilacion-pozo-ciego','pileta-cerca-pozo-ciego',
        'pozo-ciego-compartido-dos-casas'):
        return chat
    if a['service']=='evaluacion-de-pozos' or a['slug'] in ('raices-canerias-pozo-ciego','separar-pluviales-pozo-ciego','camara-septica-llena'):
        # Los trabajos a medida requieren consulta. El cotizador sirve si hay obra nueva.
        return chat if placement=='intro' else chat + estimate_link('../../','Estimar obra nueva','secondary')
    return chat + estimate_link('../../','Calcular presupuesto','secondary')

(ROOT/'assets/estudio/contacto.vcf').write_bytes(contact_card().encode('utf-8'))
for i,a in enumerate(ARTICLES):
    slug, service = a['slug'], a['service']
    modified = review_date(a)
    path = 'guias/'+slug+'/'
    title,desc,_ = SEARCH[slug]
    topics = [*a['sections'],DECISIONS[slug],FAQ[slug]]
    sections = [f'<section id="parte-{j}"><h2>{esc(h)}</h2><p>{paragraph(p, slug)}</p></section>' for j,(h,p) in enumerate(topics,1)]
    if slug=='profundidad-pozo-ciego':
        diagram = '<img src="../../assets/guias/medidas-pozo.svg" width="600" height="310" loading="lazy" alt="Ejemplo de plano de un pozo circular. Diámetro en planta de 1,20 m y profundidad en corte de 4 m. Esquema sin escala.">'
        sections[0] = sections[0].replace('</section>',diagram+'</section>')
    sections.insert(2, carousel(a))
    toc = ''.join(f'<a href="#parte-{j}">{esc(h)}</a>' for j,(h,p) in enumerate(topics,1))
    checks = ''.join('<li>'+esc(t)+'</li>' for t in a['check'])
    refs = SOURCES.get(slug,[])[:]
    if service=='biodigestores' and slug not in ('trampa-de-grasa-biodigestor','camara-lodos-biodigestor'):
        refs.append(('Manual de instalación y mantenimiento de Rotoplas (PDF)','https://rotoplas.com.ar/rtp_resources/fichas-tecnicas/Manual-Biodigestor.pdf'))
    sources = ' · '.join(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>' for label,url in refs)
    related = cards([ARTICLES[n] for n in RELATIONS[i]],'../../')
    lead = paragraph(a['intro'], slug)
    if slug in ('piso-hundido-cerca-pozo','tapa-pozo-ciego-rota'):
        lead += ' Si alguien está en peligro, llamá al <a href="tel:911">911</a> desde un lugar seguro.'
    photo = 'guias/'+slug
    eligibility = esc(COVERS[slug]['consult'])
    body = f"""<div class="wrap reading">
    <article>
      <header class="article-header">
        <div class="summary">
          <div class="byline"><span class="tag">{esc(a['category'])}</span>
            <span>Por WEC Construcciones</span></div>
          <h1>{esc(a['title'])}</h1>
          <p class="article-lead">{lead}</p>
          <div class="actions">{article_actions(a,'intro')}</div>
        </div>
        <figure class="article-image">{cover_img(slug,'../../',True)}
           <figcaption>Imagen ilustrativa · IA</figcaption>
        </figure>
      </header>
      <div class="article-layout">
        <div class="article-body">
          <p class="meta">Actualizado el <time datetime="{modified}">{date_label(modified)}</time> · Capital Federal y Gran Buenos Aires</p>
          {''.join(sections)}
          <section class="article-checklist"><h2>{esc(COVERS[slug]["cta"])}</h2>
            <p>{eligibility}</p><ul>{checks}</ul>
            <div class="actions">{article_actions(a,'article')}</div>
          </section>
          {'<p class="reference-note">Para saber más · '+sources+'</p>' if sources else ''}
          <p class="reference-note">WEC Construcciones · <a href="../../zonas/">Zonas de atención en Capital Federal y provincia de Buenos Aires</a></p>
        </div>
        <aside class="article-aside">
          <div class="aside-card">
            <details class="toc" open><summary>En este artículo</summary><nav>{toc}</nav></details>
            {oficios.reference(slug,service)}
            {wa('Consultar por WhatsApp',a['title'],'aside')}
          </div>
        </aside>
      </div>
    </article>
    {gallery('../../')}
    <section class="section"><div class="section-head"><h2>También te puede servir</h2></div>
    <div class="guide-grid">{related}</div>
    <div class="actions"><a class="inline-link" href="../">Ver los {COUNT} artículos</a></div></section>
    </div>"""
    layout(path,title,desc,body,'Article',a,image=photo,crumbs=[('Artículos','guias/'),(title,path)])


layout('trabajos/','Fotos de trabajos de pozos ciegos y cámaras',
    'Conocé obras anteriores de WEC Construcciones. Fotos de pozos ciegos, cámaras y conexiones. Consultá tu proyecto en CABA o el conurbano.',
    f"""<div class="wrap">{intro('Galería de obras','Ampliá las fotos para ver los detalles de las distintas etapas.')}
    {gallery('../')}{contact('../')}</div>""",'CollectionPage',image='pozo-interior',crumbs=[('Trabajos','trabajos/')])

zonas.build(layout,BASE,SITES,COVERS,SEARCH)
oficios.build(layout,SITES,COVERS,SEARCH)

terms=(ROOT/'templates/home-original.txt').read_text()
def original_clause(number):
    source=terms[terms.index('<section id="terms"'):]
    part=re.search(fr'<h3[^>]*>{number}\. [^<]*</h3>(.*?)(?=<h3|<p class="mt-8)',source,re.S)[1]
    return re.sub(r' class="[^"]+"','',part.strip())

info = f"""<div class="wrap">{intro('Servicio y privacidad','Términos y condiciones de WEC Construcciones · '+date_label(C['page_modified']['informacion/']))}
    <div class="article-body info-body">
    <h2>Alcance del servicio</h2>
    <p>WEC Construcciones es una empresa familiar de Enzo Javier Cárdenas, CUIT 20-44055102-6. Trabajamos en Capital Federal, el conurbano y alrededores. La disponibilidad depende de la ubicación y del trabajo. La coordinación de un contrato puede llevar hasta 10 días hábiles.</p>
    <h2 id="precios">Cómo se calcula la estimación</h2>
    <p>Las calculadoras usan tarifas de mano de obra de WEC en pesos argentinos, actualizadas el {date_label(PRICES['fecha'])}. Las fuentes que citamos sirven de referencia para fijar esos valores. El precio final depende de la evaluación del trabajo y del presupuesto escrito.</p>
    <h3>Pozo, cámaras y biodigestor</h3>
    <p>Tomamos como referencia el pozo calzado con tapa de {PRICES['pozo']['volumen']} m³ de la planilla de Plomeros ARG del {date_label(PRICES['fecha_fuente_sanitaria'])}. Para estimar el volumen de un pozo cilíndrico usamos el diámetro y la profundidad de proyecto. Si falta el diámetro, simulamos {str(PRICES['pozo']['diametro']).replace('.',',')} m. Hasta {PRICES['pozo']['volumen']} m³ se aplica la tarifa mínima de WEC. Si el pozo supera ese volumen, el adicional se estima en proporción al excedente y se redondea al múltiplo de {money(PRICES['pozo']['paso'])} más cercano. La profundidad y el diámetro los define el profesional según el terreno.</p>
    <p>La herramienta admite, solo para estimar, profundidades de 3 a 6 m, diámetros de 1 a 1,5 m y un máximo de 10 m³. Una excavación con agua, suelo inestable o acceso difícil necesita evaluación particular. Para un lote con red cloacal hay que verificar primero la conexión con la prestadora.</p>
    <p>Para la cámara séptica usamos la construcción rectangular en obra. Las cámaras de inspección cotizan por separado según el material. La instalación del biodigestor toma como referencia la cámara de lodos, la base y los muros de contención. Se evalúan el equipo, las conexiones y la disposición del efluente según el proyecto.</p>
    <h3>Caños y traslado</h3>
    <p>Sumamos instalación de cañería primaria y zanjeo simple. Para un piso duro sumamos el picado del solado en una franja estimada de medio metro de ancho. El ancho real, las interferencias y la reposición se revisan en obra. Para tendidos de más de 100 m pedimos evaluar el recorrido.</p>
    <p>La movilidad se estima una sola vez por obra sanitaria. La tarifa por kilómetro de WEC toma como referencia los valores de Minifletes. Usamos una distancia en línea recta desde Moreno o José C. Paz al punto de referencia del partido o de Capital, redondeada a 5 km. En Moreno, José C. Paz y San Miguel no sumamos adicional en el cálculo. Es una proyección para comparar zonas. No calcula la ruta de un vehículo ni aplica los mínimos comerciales de una mudanza. El domicilio, el acceso y los peajes pueden cambiar el valor. Para Brandsen, islas y accesos por agua primero confirmamos la cobertura y el traslado.</p>
    <p class="note">Fuentes de consulta · {price_sources('sanitarios','diametro','picado','km','georef','red')}</p>
    <h3 id="precios-albanileria">Superficies de albañilería</h3>
    <p>La <a href="../albanileria/#medidas">calculadora de albañilería</a> multiplica la superficie bruta por las tarifas mínima y máxima de WEC para cada tarea. Considera un paño rectangular y una base apta. No descuenta aberturas ni suma recortes, retiros, reparación de la base, materiales, viáticos ni mínimos por visita. Si la obra es pequeña, el costo de una jornada puede pesar más que los metros.</p>
    <p class="note">Fuentes de consulta · {price_sources('revoque','ceramico','porcelanato','picado')}</p>
    <h3 id="precios-piscinas">Pintura y venecitas</h3>
    <p>La <a href="../piscinas/calculadora/">calculadora de piletas</a> usa las caras interiores de una piscina rectangular de hormigón, con fondo plano o con una sola pendiente en el sentido del largo. Las medidas no incluyen escalones ni playas. Para otros diseños hace falta un relevamiento.</p>
    <p>La pintura incluye la preparación habitual y dos manos. Para colocar venecitas se requiere una base apta. WEC tomó como referencias los valores de Servidos para pintura en CABA y GBA y de Agui para la colocación de venecitas. Cada alternativa se calcula sobre la superficie interior sin redondear y se expresa al peso más cercano. No incluye materiales, traslado, vaciado, retiro de pintura dañada, reparaciones ni llenado.</p>
    <p class="note">Fuentes de consulta · {price_sources('pintura','venecitas')}</p>
    <h2>Presupuesto y pago</h2>
    <p>La estimación es provisoria y está sujeta a evaluación de la obra. Incluye la mano de obra seleccionada y el traslado indicado en pesos argentinos. Los materiales se abonan aparte. El cliente coordina la compra para el inicio de la obra. Volquetes, retiro de tierra y reposición de pisos se acuerdan expresamente.</p>
    <p>El pago en efectivo se divide en un 50 % al comenzar y un 50 % al terminar. Para obras habituales de pozo ciego estimamos hasta cinco días hábiles de ejecución, según el terreno, el acceso y las condiciones del trabajo. El presupuesto definitivo especifica tareas, materiales, plazos y garantías.</p>
    <h2 id="garantia">Garantía y responsabilidad</h2>{original_clause(4)}
    <h2>Imágenes</h2><p>Las portadas, los servicios y las guías combinan fotos de referencia e imágenes ilustrativas generadas con inteligencia artificial. El muestrario de piscinas simula los revestimientos y bordes a partir de fotografías del catálogo. La galería de trabajos realizados muestra fotos reales de WEC. Su reproducción requiere autorización.</p>
    <h2>Consultas por WhatsApp</h2>
    <p>Cuando pasás de una guía o del buscador a un servicio o una calculadora, la pestaña puede conservar el título y la ruta de la guía y la zona elegida del listado. La página de destino los toma una sola vez. Si pasaron más de cinco minutos, los descarta. El nombre y el texto que escribas quedan fuera de ese traspaso.</p>
    <p>Los datos del formulario se usan en tu navegador para preparar la consulta. Al continuar, se abre WhatsApp con el texto que podés revisar antes de enviar. El sitio no guarda tus respuestas en una base de datos propia. WhatsApp aplica sus condiciones y su política de privacidad.</p>
    <h2>Medición del sitio</h2>
    <p>WEC registra en un panel privado cuándo se abre el formulario de contacto y cuándo se hace clic para ir a WhatsApp. Anotamos la página, el botón y, si corresponde, la guía de origen. También contamos los clics directos al enlace que el navegador permite detectar.</p>
    <p>Al abrir el formulario, guardamos en el navegador un identificador aleatorio con vigencia de 90 días para estimar cuántos visitantes distintos hacen clic. Podés borrarlo al eliminar los datos del sitio. Si el navegador bloquea el almacenamiento, el identificador solo se mantiene en la página abierta. El registro de WEC no incluye tus respuestas ni el mensaje de WhatsApp.</p>
    <p>Usamos Google Analytics y Google Ads para medir visitas y clics. Nuestros eventos de contacto no incluyen el texto, el nombre ni la ubicación indicada. Un clic no acredita el envío de un mensaje ni la contratación del servicio.</p>
    <h2>Contenido de las guías</h2>
    <p>El sistema, el terreno, las instrucciones del fabricante y los requisitos de cada lugar deben verificarse antes de ejecutar una obra.</p>
    <h2>Ley aplicable y jurisdicción</h2>{original_clause(7)}
    <h2>Contacto</h2><p>Para cualquier consulta sobre el servicio o tus datos, {wa('escribinos por WhatsApp','los servicios o la privacidad de mis datos','informacion','inline-link')}.</p></div></div>"""
layout('informacion/','Términos de servicio y privacidad','Alcance de las estimaciones, materiales, garantía, condiciones de pago y privacidad de WEC Construcciones.',info,crumbs=[('Información','informacion/')])
layout('404/','Página no encontrada','Buscá la guía que necesitás.',f'<section class="page-intro wrap"><h1>Página no encontrada</h1><a class="button primary" href="{BASE}guias/">Explorar las guías</a></section>')

piscinas.site.build(layout, piscinas.home())
presupuesto_piscina.build(layout, piscinas.site)
albanileria.site.build(layout, albanileria.home())
urls = ''.join(f'<url><loc>{BASE+p}</loc><lastmod>{modified}</lastmod></url>\n' for p,modified in PAGES.items())
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+urls+'</urlset>\n')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
editorial = [{'url':'guias/'+a['slug']+'/','intencion':a['title'],'consulta':COVERS[a['slug']]['keyword'],'grupo':a['category'],'servicio':a['service'],
              'relacionados':[ARTICLES[i]['slug'] for i in RELATIONS[j]]} for j,a in enumerate(ARTICLES)]
(ROOT/'content/editorial-map.json').write_text(json.dumps(editorial,ensure_ascii=False,indent=2)+'\n')
print(f'{len(PAGES)} páginas indexables, {len(ARTICLES)} guías sanitarias y {len(piscinas.GUIDES)} de piscinas y {len(albanileria.GUIDES)} de albañilería. Base {BASE}')
