"""Páginas de servicio y enlaces con la biblioteca de WEC."""
from html import escape as esc
from components import C, PRICES, icon, wa
from estudio import carousel
from trabajos import TRABAJOS
from zonas import CARPETAS, RAMAS, FECHA, guide_links, photo, OBRAS
from services import SERVICES

# Títulos cortos para las búsquedas por trabajo y zona. El H1 explica el alcance.
BUSQUEDA = {
    'conexion-cloacal-domiciliaria':'Conexión cloacal domiciliaria en CABA y GBA',
    'camara-de-inspeccion-cloacal':'Cámaras de inspección cloacal en CABA y GBA',
    'cambio-de-canos-cloacales':'Cambio de caños cloacales en CABA y GBA',
    'separar-desagues-pluviales':'Separar pluviales de cloacas en CABA y GBA',
    'instalacion-sanitaria-segundo-bano':'Instalación sanitaria para otro baño en CABA y GBA',
    'colocacion-de-venecitas':'Colocación de venecitas en piletas de CABA y GBA',
    'reparacion-venecitas-y-pastina':'Reparación de venecitas y pastina en CABA y GBA',
    'perdidas-de-agua':'Pérdidas de agua en piletas de material en CABA y GBA',
    'impermeabilizacion-piscinas':'Impermeabilización de piscinas en CABA y GBA',
    'bordes-atermicos-y-solarium':'Bordes atérmicos y solárium de piletas en CABA y GBA',
    'reformas-de-piletas':'Reformas de piletas en CABA y Gran Buenos Aires',
    'albanil-a-domicilio':'Albañil a domicilio en CABA y Gran Buenos Aires',
    'colocacion-de-ceramicos':'Colocación de cerámicos en CABA y Gran Buenos Aires',
    'contrapisos-y-carpetas':'Contrapisos y carpetas en CABA y Gran Buenos Aires',
    'revoques-interiores-exteriores':'Revoque grueso y fino en CABA y Gran Buenos Aires',
    'humedad-en-paredes':'Reparación de paredes con humedad en CABA y GBA',
    'paredes-y-aberturas':'Albañil para paredes y aberturas en CABA y GBA',
}

SANIDAD = {
    'conexion':('AySA, solicitud de conexión','https://www.aysa.com.ar/portal/no-follow/tramites/Solicitar_conexion'),
    'absa':('ABSA, trámites comerciales','https://www.aguasbonaerenses.com.ar/usuarios/tramites-comerciales/'),
    'marco':PRICES['fuentes']['red'],
    'guia':('Guía de instalaciones sanitarias, AySA (PDF)','https://www.aysa.com.ar/media-library/usuarios/tramites_online/Guia_para_ejecucion_de_instalaciones_sanitarias_domiciliarias.pdf'),
    'lluvia':('ABSA, separación de pluviales','https://www.aguasbonaerenses.com.ar/noticias/153'),
    'srt':('SRT, espacios confinados (PDF)','https://www.argentina.gob.ar/sites/default/files/ft_espacios_confinados_ago2021.pdf'),
    'fallas':('EPA, fallas en sistemas sépticos (inglés)','https://www.epa.gov/septic/resolving-septic-system-malfunctions')
}
TOOLS = {
    'tendido':('#calcular-tendido','Calcular cañería nueva'),
    'inspeccion':('#calcular-inspeccion','Estimar una cámara nueva'),
    'pileta':('piscinas/calculadora/','Calcular pintura y venecitas'),
    'muestras':('piscinas/#muestras','Probar colores y bordes'),
    'revoque':('albanileria/#medir-revoque','Estimar revoque'),
    'ceramico':('albanileria/#medir-ceramico','Estimar cerámicos de pared'),
    'porcelanato':('albanileria/#medir-porcelanato','Estimar porcelanato')
}

# El primer artículo identifica el servicio principal. Para el resto elegimos
# la asociación más específica y evitamos dos llamadas rivales en el lateral.
BY_GUIDE={}
for key,job in TRABAJOS.items():
    for slug in job['guides']:
        BY_GUIDE.setdefault(slug,key)
for key,job in TRABAJOS.items():
    BY_GUIDE[job['guides'][0]]=key
BY_GUIDE.update({
    'anular-pozo-ciego':'evaluacion-de-pozos',
    'casa-sin-cloacas':'pozos-ciegos',
    'camara-inspeccion-camara-septica':'camara-de-inspeccion-cloacal',
    'pozo-ciego-o-caneria-tapada':'cambio-de-canos-cloacales',
    'vuelve-agua-inodoro-pozo-ciego':'cambio-de-canos-cloacales',
    'capacidad-biodigestor-vivienda':'biodigestores',
    'pozo-ciego-rebalsa-cuando-llueve':'evaluacion-de-pozos',
    'pozo-ciego-para-bano':'pozos-ciegos',
    'pintar-bordes-atermicos-pileta':'bordes-atermicos-y-solarium',
    'porcelanato-o-venecitas-pileta':'reformas-de-piletas',
    'pintar-sobre-venecitas-pileta':'reparacion-venecitas-y-pastina',
    'pintura-epoxi-pileta-de-cemento':'pintura-de-piletas',
    'pileta-pierde-agua-hasta-luz':'perdidas-de-agua',
    'membrana-liquida-para-piletas':'impermeabilizacion-piscinas',
    'placas-antihumedad-o-revoque':'humedad-en-paredes',
    'renovar-bano-sin-sacar-azulejos':'reformas-de-banos'
})
POOL_ESTIMATE={'precio-pintar-pileta','precio-venecitas-por-metro','litros-pintura-para-pileta','pintura-para-piletas-color-arena',
               'pintar-pileta-de-material','pintura-o-venecitas','de-pintura-a-venecitas',
               'pintura-epoxi-pileta-de-cemento','porcelanato-o-venecitas-pileta'}


def path_for(key):
    return CARPETAS[TRABAJOS[key]['trade']]+'servicios/'+key+'/'


def study(key):
    job=TRABAJOS[key]
    return {'slug':'servicio-'+key,'title':job['title'],
            'notice':{'s':'obra','a':'institucional','p':'areas'}[job['trade']]}


def reference(slug, fallback=None):
    key=BY_GUIDE.get(slug,fallback)
    service=TRABAJOS[key] if key in TRABAJOS else SERVICES[key]
    return f'<a class="service-reference" href="../../servicios/{key}/"><small>Servicio relacionado</small>{esc(service["short"])}</a>'


def service_list(trade):
    return [(job['short'],path_for(k)) for k,job in TRABAJOS.items() if job['trade']==trade]


def menu(trade,prefix):
    links=''.join(f'<a href="{prefix}{path_for(k)}"><strong>{esc(v["short"])}</strong><span>{esc(v["summary"])}</span></a>'
                  for k,v in TRABAJOS.items() if v['trade']==trade)
    return f'<nav class="works-menu" aria-label="Servicios de {RAMAS[trade].lower()}">{links}</nav>'


def directory(layout,trade,sites):
    folder=CARPETAS[trade]
    path=folder+'servicios/'
    site=sites[folder[:-1]]
    if trade=='p':
        title='Arreglos y renovación de piletas en CABA y GBA'
        desc='Elegí la reparación de tu piscina de material. Consultá por pintura, venecitas, pérdidas y bordes. Medí la superficie para comparar dos terminaciones.'
        lead='¿Querés cambiar el aspecto de la pileta o hay algo que dejó de funcionar? Si también pierde agua, empezá por ahí. La revisión puede cambiar qué parte del revestimiento conviene conservar.'
        film='agua'
        caption='Pintura o venecitas'
        tip='Para comparar costos con las medidas de una piscina rectangular, calculá la superficie de fondo y paredes. Si preferís elegir la terminación primero, podés combinar las muestras con distintos bordes.'
        controls='<a class="button primary" href="../calculadora/">Calcular mano de obra</a><a class="button secondary" href="../#muestras">Ver el muestrario</a>'
    else:
        title='Trabajos de albañilería en Capital Federal y GBA'
        desc='Buscá un albañil por tipo de trabajo. Desde cerrar una canaleta hasta renovar el baño. Elegí el servicio y consultá por una obra en CABA o el conurbano.'
        lead='Para un arreglo chico podés reunir en una sola consulta las tareas de varios ambientes. Si vas a renovar un baño o una terraza, contanos también qué sectores necesitás seguir usando durante la obra.'
        film='patio'
        caption='¿Tenés las medidas del ambiente?'
        tip='Con el ancho y el alto de una pared o las dimensiones del piso podés estimar los metros cuadrados. Para cerámicos de pared, porcelanato, revoque y piso de hormigón vas a ver también una referencia de mano de obra.'
        controls='<a class="button primary" href="../#medidas">Calcular m² y precio</a><a class="button secondary" href="../guias/">Buscar por problema</a>'
    figure,alt=photo(folder+film,'../../',sites,{})
    body=f'''<div class="wrap area-home">
      <header class="local-hero">
        <div><p class="eyebrow">{site.label} · Servicios</p><h1>{title}</h1>
        <p class="local-intro">{lead}</p><div class="actions">{wa("Pedir un presupuesto",site.topic,site.path+"-servicios")}
        <a class="button secondary" href="../../zonas/">Ver zonas</a></div></div>
        {figure}
      </header>{menu(trade,'../../')}
      <section class="works-extra"><div><h2>{caption}</h2><p>{tip}</p></div>
        <div class="actions">{controls}</div></section></div>'''
    layout(path,title,desc,body,'CollectionPage',topic=site.topic,image=folder+film,
           crumbs=[('Servicios',path)],listing=service_list(trade),modified_on=FECHA,
           directory=True,alt=alt)


def area_link(seg,slug,prefix):
    top=[s for s,a in OBRAS.items() if a['links'][0]==(seg,slug)]
    return ''.join(f'<a href="{prefix}zonas/{k}/">{esc(OBRAS[k]["title"])}</a>' for k in top[:2])


def build(layout,sites,covers,search):
    for trade in ('a','p'):
        directory(layout,trade,sites)
    for key,job in TRABAJOS.items():
        seg=job['trade']
        folder=CARPETAS[seg]
        path=path_for(key)
        prefix='../'*path.count('/')
        source=sites[folder[:-1]].sources if folder else SANIDAD
        title=job['title']
        figure,alt=photo(folder+job['photo'],prefix,sites,covers)
        linkset=[(seg,g) for g in job['guides']]
        official=' · '.join(f'<a target="_blank" rel="noopener noreferrer" href="{esc(url)}">{esc(name)}</a>'
                            for name,url in (source[k] for k in job['refs']))
        inputs=''.join(f'<label><input type="checkbox" value="{esc(x)}"><span>{esc(x)}</span></label>' for x in job['tasks'])
        tool=''
        if job['tool']:
            target,caption=TOOLS[job['tool']]
            tool=f'<a href="{prefix}{target}" class="inline-link">{caption}</a>'
        options=f'''<aside class="local-brief" id="pedido">
        <h2>Pedí un presupuesto</h2><div class="brief-controls" hidden>
          <fieldset><legend>{esc(job['prompt'])}</legend>{inputs}</fieldset>
          <p class="note">Marcá lo que corresponda. Al continuar podés indicar tu zona y agregar detalles.</p>
        </div>
        {wa('Preparar consulta',title,'trabajo-pedido')}
        <div class="other-work">{tool}<a class="inline-link" href="{prefix}zonas/">Ver localidades</a></div></aside>'''
        links=area_link(seg,job['guides'][0],prefix)
        body=f'''<div class="wrap trade-page" data-trade="{seg}">
          <header class="local-hero">
            <div><p class="eyebrow">{icon('pin')}Capital Federal y Gran Buenos Aires</p>
              <h1>{esc(title)}</h1><p class="local-intro">{esc(job['lead'])}</p>
              <div class="actions">{wa('Consultar por WhatsApp',title,'trabajo-inicio')}
                <a class="button secondary" href="#pedido">Armar mi pedido</a></div></div>
            {figure}
          </header>
          <div class="local-columns">
            <div class="local-story">
              <section id="parte-1"><h2>{esc(job['question'])}</h2>
                <p>{esc(job['review'])}</p><p>{esc(job['case'])}</p></section>
              <section id="parte-2"><h2>{esc(job['price'])}</h2>
                <p>{esc(job['detail'])}</p></section>
              <p class="work-sources">Referencias · {official}</p>
              {carousel(study(key),prefix)}
              <section id="parte-3"><h2>Consultas relacionadas</h2>
                {guide_links(linkset,prefix,sites,search)}
                {wa('Consultar por mi obra',title,'trabajo-final')}
              </section>
            </div>{options}
          </div>
          <nav class="local-end" aria-label="Servicios y zonas">{links}<a href="../">Ver todos los servicios</a><a href="{prefix}zonas/">Buscá tu barrio o localidad</a></nav>
        </div>'''
        layout(path,title,job['desc'],body,topic=title,image=folder+job['photo'],
               crumbs=[('Servicios',folder+'servicios/'),(job['short'],path)],
               service=job['short'],search_title=BUSQUEDA.get(key),directory=True,with_ads=True,
               modified_on=C['page_modified'].get(path,FECHA),alt=alt)
