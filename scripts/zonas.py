"""Cobertura local de WEC. La cartografía es estática y no solicita ubicación."""
from html import escape as esc
import json
from components import ROOT, PHOTOS, icon, wa, reading_image
from obras_locales import OBRAS
from estudio import carousel
from services import SERVICES
from trabajos import TRABAJOS

ZONAS = json.loads((ROOT/'content/zonas.json').read_text())
MAPA = json.loads((ROOT/'content/mapa-amba.json').read_text())
GRUPOS = {'caba':'Capital Federal', 'oeste':'Zona Oeste', 'norte':'Zona Norte',
          'sur':'Zona Sur', 'plata':'Gran La Plata'}
RAMAS = {'s':'Obras sanitarias','p':'Reparación de piletas','a':'Albañilería'}
TITULOS = {'s':'Pozos y desagües','p':'Piscinas','a':'Albañilería'}
CARPETAS = {'s':'','p':'piscinas/','a':'albanileria/'}
FECHA = '2026-12-26'


def label(slug):
    return 'CABA' if slug=='caba' else ZONAS[slug]['name']


def district_title(slug):
    zone = ZONAS[slug]
    return 'Capital Federal · CABA' if slug=='caba' else zone['name']+' · '+GRUPOS[zone['area']]


def district_art(slug):
    article=OBRAS[slug]
    return dict(title=article['title'],slug='zonas-'+slug,notice={'s':'obra','p':'areas','a':'institucional'}[article['links'][0][0]])


def map_panel():
    water='Río de la Plata'
    paths=''
    for key,data in MAPA.items():
        if key=='brandsen':
            paths+=f'<path class="by-request" d="{data}"><title>Brandsen · Consultá cobertura</title></path>'
        else:
            region=ZONAS[key]['area']
            paths+=f'<a href="{key}/" data-map="{key}" data-region="{region}" aria-label="{label(key)}" tabindex="-1"><title>{label(key)}</title><path d="{data}"/></a>'
    names=[('caba',504,357),('pilar',317,306),('moreno',342,421),('zarate',263,172),
           ('lujan',226,350),('la-plata',612,526),('canuelas',347,576),('quilmes',551,427)]
    notes=''
    for key,x,y in names:
        cx,cy=ZONAS[key]['center']
        notes+=f'<circle cx="{cx}" cy="{cy}" r="3.6"/><text x="{x}" y="{y}">{label(key)}</text>'
    return f'''<figure class="region-map">
        <svg viewBox="138 53 604 665" role="group" aria-label="Mapa de consulta del AMBA. Cada partido tiene un enlace en la lista." xmlns="http://www.w3.org/2000/svg">
          <defs><pattern id="map-grid" patternUnits="userSpaceOnUse" width="44" height="44"><path d="M44 0H0V44" stroke="#b4bcbb" fill="none" opacity=".22"/></pattern></defs>
          <rect x="138" y="53" width="604" height="665" fill="url(#map-grid)"/>
          <g class="map-areas">{paths}</g>
          <g class="map-labels">{notes}
          <text class="water" transform="translate(529 285) rotate(28)">{water}</text>
          <path d="M688 142v-28l-6 10 6-16 6 16-6-10" fill="none" stroke="#685e50" stroke-width="1.8"/><text x="681" y="101">N</text></g>
        </svg>
        <figcaption id="map-caption">{icon('pin')}<span>Elegí una zona en el mapa o en el listado.</span></figcaption>
    </figure>'''


def work_options():
    # Usamos los destinos publicados. La misma obra no necesita una URL por barrio.
    options=['<option value="">Ver trabajos por zona</option>']
    names={'camaras-septicas':'Cámaras sépticas','evaluacion-de-pozos':'Reparar o sellar un pozo',
           'reparacion-venecitas-y-pastina':'Reparar venecitas y pastina','impermeabilizacion-piscinas':'Impermeabilizar la pileta',
           'reformas-de-piletas':'Reformar la pileta','cambio-banera-por-ducha':'Cambiar bañera por ducha',
           'revoques-interiores-exteriores':'Revoques','impermeabilizacion-de-terrazas':'Impermeabilizar la terraza'}
    for key, title in RAMAS.items():
        options.append(f'<optgroup label="{title}">')
        for slug, job in {**SERVICES, **TRABAJOS}.items():
            if job.get('trade','s')==key:
                text=names.get(slug,job['short'])
                options.append(f'<option value="../{CARPETAS[key]}servicios/{slug}/">{esc(text)}</option>')
        options.append('</optgroup>')
    return ''.join(options)


def hub(layout, base):
    groups=''
    items=[]
    groups_nav=''
    for key,group in GRUPOS.items():
        groups_nav+=f'<a href="#{key}">{group}</a>'
        parts=''
        for slug,d in sorted(ZONAS.items()):
            if d['area']!=key:
                continue
            name=d['name'] if slug!='caba' else 'Capital Federal (CABA)'
            search='|'.join([name,*d['towns'],slug,group,*d['aliases']])
            parts+=f'''<a class="area-entry" href="{slug}/" data-area="{slug}" data-partido="{esc(d['name'])}" data-towns="{len(d["towns"])}" data-locations="{esc(search)}">
                <strong>{name}</strong><span>{esc(OBRAS[slug]['title'])}</span>
                </a>'''
            items.append((name,'zonas/'+slug+'/'))
        groups+=f'<section id="{key}" class="area-group"><h2>{group}</h2><div class="area-list">{parts}</div></section>'
    gallery=wa('Consultar cobertura','cobertura fuera del listado','zonas','inline-link')
    body=f'''<div class="wrap area-home">
      <div class="area-panel">
        <div class="area-search">
          <p class="eyebrow">Zonas de atención</p>
          <h1>¿Dónde es la obra?</h1>
          <p>Buscá tu barrio de Capital Federal o tu localidad del AMBA. Si ya sabés qué trabajo necesitás, elegilo para ir directo al servicio.</p>
          <div class="area-finder needs-js">
            <label for="area-work">¿Qué necesitás?</label>
            <select id="area-work">{work_options()}</select>
            <label for="area-query">Barrio, localidad o partido</label>
            <div class="search-box">{icon('search')}<input type="search" id="area-query" aria-controls="area-matches" autocomplete="off" placeholder="Ej. Villa Devoto o Paso del Rey"></div>
            <div id="area-matches" hidden>
              <p class="note" role="status"></p><div class="match-links"></div>
              <p class="unknown-place" hidden>Si tu zona no aparece, podemos revisar el acceso y la disponibilidad. {gallery}</p>
            </div>
          </div>
          <nav class="area-shortcuts" aria-label="Ir al listado por zona">{groups_nav}</nav>
        </div>
        {map_panel()}
      </div>
      <p class="map-source">Mapa orientativo adaptado del IGN vía <a href="https://www.argentina.gob.ar/georef/descarga-de-la-base-completa" rel="noopener" target="_blank">Georef</a> ·
        <a href="https://buenosaires.gob.ar/sindicaturageneral/comunas" rel="noopener" target="_blank">Barrios de CABA</a> ·
        <a href="https://www.argentina.gob.ar/dami/centro/amba" rel="noopener" target="_blank">AMBA</a>. Confirmamos disponibilidad según la dirección y el trabajo.</p>
      <div class="area-groups">{groups}</div>
      <section class="area-coverage"><h2>Traslados desde Moreno y José C. Paz</h2>
        <p>En obras sanitarias, la <a class="inline-link" href="../#presupuesto">calculadora de mano de obra</a> estima la movilidad según el partido. Para CABA elegí Capital Federal. En piscinas y albañilería la evaluamos con cada pedido. En las islas y en Brandsen confirmá la cobertura antes de organizar la visita.</p>
        {wa('Preguntar por mi localidad','cobertura y traslado','zonas-consulta')}</section>
      </div>'''
    layout('zonas/','Zonas de atención en CABA y el AMBA',
           'Buscá tu barrio o partido y consultá por pozos ciegos, biodigestores, arreglos de piletas y albañilería en Capital Federal y el Gran Buenos Aires.',
           body,'CollectionPage',topic='disponibilidad en mi zona',crumbs=[('Zonas de atención','zonas/')],
           listing=items,modified_on=FECHA,local=True)


def photo(path, prefix, sites, covers):
    folder,_,name=path.partition('/')
    if folder in sites:
        site=sites[folder]
        img=site.photo(name,prefix,main=True)
        credit=site.credit(name)
        alt=site.photos[name][2]
    else:
        if name:
            alt=covers[name]['alt']
            w,h,credit=656,368,'Imagen ilustrativa · IA'
        else:
            alt=next(p['alt'] for p in PHOTOS if p['file']==path+'.webp')
            w,h,credit=600,620,'Trabajo de WEC'
        img=f'<img src="{prefix}assets/{path}.webp" alt="{esc(alt)}" width="{w}" height="{h}" fetchpriority="high">'
        if name:
            img=reading_image(prefix,path,w,'(max-width: 960px) 90vw, 560px',img)
        else:
            img=f'<picture><source type="image/avif" media="(max-width: 700px)" srcset="{prefix}assets/opt/{path}-600.avif">{img}</picture>'
    return f'<figure class="local-photo">{img}<figcaption>{credit}</figcaption></figure>',alt


def guide_links(links, prefix, sites, search):
    html=''
    for field,slug in links:
        folder=CARPETAS[field]
        title=sites[folder[:-1]].index[slug]['seo'] if folder else search[slug][0]
        html+=f'<li><a href="{prefix}{folder}guias/{slug}/">{esc(title)}</a></li>'
    return f'<ul class="local-reads">{html}</ul>'


def options(slug,d,article):
    group=article['links'][0][0]
    place='Barrio' if slug=='caba' else 'Localidad'
    sample='Escribí tu barrio' if slug=='caba' else 'Escribí tu localidad'
    values=''.join(f'<option value="{esc(t)}"></option>' for t in d['towns'])
    tasks=''.join(f'<label><input type="checkbox" value="{esc(item)}"><span>{esc(item)}</span></label>' for item in article['tasks'])
    others=''.join(wa(t,t+' en '+d['name'],'local-'+k,'inline-link') for k,t in TITULOS.items() if k!=group)
    return f'''<aside class="local-brief" id="pedido">
      <h2>Pedí un presupuesto</h2>
      <div class="brief-controls" hidden>
      <label class="town-picker">{place} de la obra<input type="text" list="nearby" placeholder="{sample}" maxlength="70" autocomplete="off"></label>
      <datalist id="nearby">{values}</datalist>
      <fieldset><legend>¿Qué querés incluir?</legend>{tasks}</fieldset>
      <p class="note">Podés elegir más de una opción o contarnos otro detalle al continuar.</p></div>
      {wa('Preparar consulta',article['title'],'local-pedido')}
      <div class="other-local"><p>Otros trabajos en {label(slug)}</p>{others}</div>
    </aside>'''


def build(layout, base, sites, covers, search):
    hub(layout,base)
    for slug,d in ZONAS.items():
        article=OBRAS[slug]
        path='zonas/'+slug+'/'
        name=d['name']
        seg=article['links'][0][0]
        label_local=district_title(slug)
        tool={'s':('#presupuesto','Estimar mano de obra'),'a':('albanileria/#medidas','Calcular superficie'),'p':('piscinas/#muestras','Probar revestimientos')}[seg]
        for keys,href,caption in (
            (('moreno','la-matanza','zarate','florencio-varela'),'servicios/evaluacion-de-pozos/','Reparación y sellado'),
            (('general-rodriguez','escobar','san-vicente'),'#calcular-biodigestor','Estimar instalación'),
            (('berazategui','jose-c-paz','la-plata'),'#calcular-tendido','Calcular cañería nueva'),
            (('marcos-paz',),'#calcular-camara','Estimar una cámara séptica'),
            (('malvinas-argentinas',),'#calcular-inspeccion','Estimar una cámara nueva'),
            (('pilar','almirante-brown','ituzaingo','ensenada','ezeiza'),'piscinas/calculadora/','Calcular pintura y venecitas'),
            (('tigre',),'piscinas/servicios/perdidas-de-agua/','Revisión de pérdidas'),
            (('san-isidro',),'piscinas/servicios/bordes-atermicos-y-solarium/','Reparación de bordes'),
            (('moron','berisso','san-fernando','lomas-de-zamora'),'albanileria/#medir-revoque','Estimar revoque'),
            (('tres-de-febrero','avellaneda','esteban-echeverria'),'albanileria/#medir-ceramico','Estimar cerámicos de pared'),
            (('general-san-martin',),'albanileria/#medir-porcelanato','Estimar porcelanato'),
            (('vicente-lopez','quilmes'),'albanileria/servicios/impermeabilizacion-de-terrazas/','Impermeabilización de terrazas'),
            (('merlo','lanus'),'albanileria/#medir-patio','Estimar piso de hormigón'),
        ):
            if slug in keys:
                tool=(href,caption)
                break
        photo_html,alt=photo(article['photo'],'../../',sites,covers)
        controls=options(slug,d,article)
        study=district_art(slug)
        where='Barrios de Capital Federal' if slug=='caba' else 'Localidades de referencia'
        near_text=', '.join(d['towns'])
        siblings=[k for k,i in ZONAS.items() if i['area']==d['area'] and k!=slug]
        def offset(k):
            return sum((x-y)**2 for x,y in zip(d['center'],ZONAS[k]['center']))
        around=''.join(f'<a href="../{k}/">{label(k)}</a>' for k in sorted(siblings,key=offset)[:3])
        body=f'''<div class="wrap local-page" data-district="{esc(name)}" data-trade="{seg}">
        <header class="local-hero">
          <div><p class="eyebrow">{icon('pin')}{esc(label_local)}</p>
          <h1>{esc(article['title'])}</h1><p class="local-intro">{esc(article['lead'])}</p>
          <div class="actions">{wa('Consultar por WhatsApp', article['title'],'local-inicio')}
            <a href="#pedido" class="button secondary">Armar mi pedido</a></div></div>
          {photo_html}
        </header>
        <div class="local-columns">
          <div class="local-story">
            <section id="parte-1"><h2>{esc(article['heading'])}</h2>
              <p>{esc(article['check'])}</p><p>{esc(article['scope'])}</p></section>
            <section id="parte-2" class="local-office">
              <h2>{esc(article['source'])}</h2><p>{esc(article['context'])}</p>
              <a href="{esc(d['source'])}" rel="noopener noreferrer" target="_blank">Ver la información oficial</a>
            </section>
            {carousel(study)}
            <section id="parte-3"><h2>Antes de contratar</h2>
              {guide_links(article['links'],'../../',sites,search)}
              <a class="button secondary" href="../../{tool[0]}">{tool[1]}</a></section>
          </div>
          {controls}
        </div>
        <section class="area-neighbors"><h2>{where}</h2>
          <p>{esc(near_text)}.</p><p>Confirmamos la disponibilidad según el domicilio y el tipo de obra.</p>
          <nav aria-label="Otras zonas">{around}<a href="../">Ver todas las zonas</a></nav>
        </section></div>'''
        layout(path,article['title'],article['desc'],body,topic=article['title'],image=article['photo'],
               crumbs=[('Zonas de atención','zonas/'),(label(slug),path)],scope=name,service=RAMAS[seg],
               local=True,with_ads=True,modified_on=FECHA,alt=alt,theme=CARPETAS[seg][:-1])
