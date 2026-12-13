"""Portada y guías de piscinas. Se generan junto con el resto de WEC."""
from html import escape as esc

from components import guide_links, C, ROOT, icon, wa, location_fields
from estudio import carousel as ads
from guias_piscinas import GUIDES, SOURCES

PHOTOS = {
    'skimmer': (1000,667,'Nivel del agua por debajo de la boca del skimmer de una pileta'),
    'deck': (1540,886,'Pileta de agua turquesa junto a un deck de madera'),
    'agua': (1600,900,'Piscina llena con escalones bajo el agua y borde claro'),
    'pintada': (1599,899,'Terminación azul en las paredes y escalones de una pileta de material'),
    'borde': (1000,563,'Borde perimetral claro alrededor de una piscina pintada de azul'),
    'material': (1000,750,'Pared y fondo de una pileta con revestimiento continuo y bocas de retorno'),
    'escalones': (1000,750,'Escalones integrados en una piscina de material de terminación clara'),
    'pared': (1000,762,'Encuentro entre el borde y la pared de una pileta vacía'),
    'esquina': (1000,762,'Terminación del fondo y las esquinas de una pileta de material'),
    'venecitas-sueltas': (1000,667,'Venecitas azules desprendidas cerca de la línea de agua'),
    'pintura-suelta': (1000,667,'Pintura celeste ampollada y descascarada en una pared de la pileta'),
    'fisura': (1000,667,'Fisura en una pared de la pileta junto a la escalera'),
    'venecitas': (1600,900,'Piscina revestida con venecitas turquesas y escalones sumergidos'),
}
GENERATED = {'skimmer','venecitas','venecitas-sueltas','pintura-suelta','fisura'}
TILES = ['Nature Bali','Aqua','Blanco','Arena','Gris','Verde tornasol','Celeste claro','Niebla celeste',
         'Mix blanco, celeste y azul','Mix celeste y azul','Verde aguamarina','Niebla azul','Piedra Bali']
EDGES = ['Blanco','Marfil','París','Gris','Perla']
INDEX = {a['slug']:a for a in GUIDES}
HOME_TOPIC = 'Reparación de piscinas de material'
NAV = [('Inicio','#inicio'),('Reparaciones','#reparaciones'),('Revestimientos','#muestras'),
       ('Artículos','guias/'),('Contacto','#contacto')]


def chat(label, topic, position, style='whatsapp'):
    return wa(label, topic or HOME_TOPIC, 'piscinas-'+position, style)


def header(prefix,topic):
    items = [('pin','Capital Federal y Gran Buenos Aires'), ('tools','Reparación de piscinas de material'),
             ('receipt','Presupuestos por WhatsApp'),('tools','Pintura, venecitas y bordes')]
    line = ''.join(f'<span>{icon(symbol)}{label}</span>' for symbol,label in items)
    links = ''.join(f'<a href="{prefix}piscinas/{url}">{label}</a>' for label,url in NAV)
    links += chat('Presupuesto',topic,'menu','primary header-cta')
    return f'''<a class="skip-link" href="#contenido">Saltar al contenido</a>
    <div class="announcement-bar">
      <a class="offers" href="{prefix}piscinas/#contacto" aria-label="Consultar por piscinas en Capital Federal y Gran Buenos Aires">
        <span class="ticker" aria-hidden="true"><span>{line}{line}</span><span>{line}{line}</span></span>
      </a>
      <button class="pause-strip" type="button" aria-label="Pausar avisos">Pausar</button>
      <a class="bar-phone" href="tel:+{C['phone']}">{icon('phone')}{C['display_phone']}</a>
    </div>
    <header id="header" class="header">
      <div class="wrap header-inner">
        <a class="brand" href="{prefix}piscinas/#inicio">WEC Construcciones<small>Piscinas</small></a>
        <nav class="desktop-nav" aria-label="Principal">{links}</nav>
        <details class="mobile-nav"><summary aria-label="Menú principal"><i></i><i></i><i></i></summary>
          <nav aria-label="Principal móvil">{links}</nav></details>
      </div>
    </header>'''


def footer(prefix,topic):
    return f'''<footer id="main-footer" class="footer"><div class="wrap">
      <strong>WEC Construcciones · Piscinas</strong>
      <nav aria-label="Al pie"><a href="{prefix}piscinas/">Piscinas</a>
        <a href="{prefix}piscinas/#muestras">Muestrario</a><a href="{prefix}piscinas/guias/">Artículos</a>
        <a href="{prefix}piscinas/#contacto">Contacto</a><a href="{prefix}">Pozos y biodigestores</a>
      </nav><p>© 2026 WEC Construcciones · Capital Federal y Gran Buenos Aires</p>
    </div></footer>
    {chat('', topic, 'flotante', 'floating')}
    <dialog class="lightbox" aria-label="Vista ampliada"><button type="button" class="close" aria-label="Cerrar foto">{icon('close')}</button>
      <figure><img alt=""><figcaption></figcaption></figure>
    </dialog>
    <dialog id="consulta" aria-labelledby="consulta-titulo">
      <button type="button" class="close" aria-label="Cerrar consulta">{icon('close')}</button>
      <form id="consulta-form" method="dialog">
        <h2 id="consulta-titulo">Consultá por tu pileta</h2><p id="tema"></p>
        {location_fields('piscinas',fees=False)}
        <label>Contanos qué pasa <small>(opcional)</small><textarea name="detalle" maxlength="600" rows="3" placeholder="Por ejemplo, se levantó la pintura de los escalones."></textarea></label>
        <button class="button whatsapp" type="submit">{icon('wa')}Continuar en WhatsApp</button>
        <p class="note">Podés revisar el mensaje y adjuntar fotos en WhatsApp. La web usa tus datos para preparar la consulta en tu dispositivo.</p>
      </form>
    </dialog>'''


def photo(name, prefix, *, main=False, hero=False, thumb=False):
    w,h,alt = PHOTOS[name]
    src = f'{prefix}assets/piscinas/{name}'
    load = 'fetchpriority="high"' if main else 'loading="lazy" decoding="async"'
    sizes = '100vw' if hero else '(max-width: 740px) 92vw, 560px' if main else '(max-width: 700px) 90vw, 385px'
    if thumb:
        return f'<img src="{src}-sm.webp" width="{w}" height="{h}" alt="{esc(alt)}" {load}>'
    return f'<img src="{src}.webp" srcset="{src}-sm.webp 600w, {src}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {load}>'


def credit(name):
    return 'Imagen ilustrativa · IA' if name in GENERATED else 'Foto de referencia'


def hero():
    slides = [
        ('deck','Reparación de<br>piscinas','¿Tu pileta pierde agua, se agrietó o perdió venecitas? Evaluamos la reparación y las opciones de terminación.',
         'Ver reparaciones','#reparaciones',HOME_TOPIC),
        ('venecitas','Venecitas y<br>revestimientos','Reponemos paños sueltos y renovamos piletas pintadas. Probá colores y bordes en el muestrario.',
         'Probar combinaciones','#muestras','Revestimiento de piscina con venecitas'),
        ('pintada','Pintura para<br>piletas de material','¿Se descascaró la pintura? Antes de repintar, revisamos qué capas se pueden conservar y qué necesita la superficie.',
         'Ver guía de pintura','guias/pintar-pileta-de-material/','Repintado de una pileta de material'),
    ]
    html = dots = ''
    for i,(name,title,copy,label,target,topic) in enumerate(slides):
        tag = 'h2' if i else 'h1'
        html += f'''<div class="swiper-slide {'current' if not i else ''}" role="group" aria-label="{i+1} de 3" {'inert' if i else ''}>
            <picture>{photo(name,'../',main=not i,hero=True)}</picture>
            <div class="slide-content">
              <p class="location-title">{icon('pin')}Capital Federal y Gran Buenos Aires</p>
              <{tag}>{title}</{tag}><p class="hero-sub">{copy}</p>
              <div class="actions">{chat('Pedir presupuesto',topic,'portada','primary')}<a class="button glass" href="{target}">{label}</a></div>
            </div>
            <small class="photo-note">{credit(name)}</small>
          </div>'''
        dots += f'<button type="button" aria-label="Mostrar {title.replace("<br>"," ").lower()}" aria-pressed="{str(not i).lower()}" data-index="{i}"></button>'
    return f'''<section id="inicio" class="swiper-container-hero" aria-roledescription="carrusel" aria-label="Reparaciones de piscinas">
        {html}<button class="slide-control prev" aria-label="Anterior">{icon('left')}</button>
        <button class="slide-control next" aria-label="Siguiente">{icon('right')}</button>
        <div class="slide-nav">{dots}<button class="rotation" aria-label="Pausar fotos del carrusel">Pausar fotos</button></div>
      </section>'''


def head(title,desc=''):
    return f'<div class="section-head"><h2>{title}</h2>'+ (f'<p>{desc}</p>' if desc else '')+'</div>'


def cards(slugs, prefix):
    result = ''
    for slug in slugs:
        a = INDEX[slug]
        result += f'''<a class="guide-card" href="{prefix}piscinas/guias/{slug}/">
          <span class="card-image">{photo(a['photo'],prefix,thumb=True)}<small class="photo-note">{credit(a['photo'])}</small></span>
          <span class="tag">{a['category']}</span><h3>{esc(a['title'])}</h3>
          <p>{esc(a['summary'])}</p><span class="inline-link">Leer artículo</span></a>'''
    return result


def options(code, labels, selected):
    kind = 'revestimiento' if code=='v' else 'borde'
    rows = ''
    for i,label in enumerate(labels,1):
        name = 'Venecitas '+label if code=='v' and label!='Piedra Bali' else label
        rows += f'''<button type="button" data-name="{name}" aria-label="{name}" aria-pressed="{str(i==selected).lower()}">
          <img src="../assets/piscinas/muestras/{code}{i}.webp" loading="lazy" alt="" width="120" height="120"><span>{label}</span>
        </button>'''
    return f'''<div class="samples" data-choice="{kind}">
      <div class="sample-head"><h3>{'Revestimiento' if code=='v' else 'Borde atérmico'}</h3>
       <div class="sample-controls"><button class="back" type="button" aria-label="Anterior de {kind}">{icon('left')}</button>
       <span class="counter">{selected} / {len(labels)}</span><button class="forward" type="button" aria-label="Siguiente de {kind}">{icon('right')}</button></div>
      </div><div class="swatches" role="group" aria-label="Muestras de {kind}">{rows}</div>
    </div>'''


def studio():
    preview = (ROOT/'templates/piscina.svg').read_text()
    return f'''<section class="section pale" id="muestras"><div class="wrap">
      {head('Combiná venecitas y bordes','Elegí un revestimiento y un borde para verlos juntos. Podés enviar tu combinación por WhatsApp.')}
      <div class="studio">
        <figure class="preview">{preview}
          <figcaption><strong aria-live="polite" id="selection">Venecitas Aqua · Borde blanco</strong>
          <span>Simulación ilustrativa. El tono varía con la luz y el agua.</span></figcaption>
        </figure>
        <div class="selector">
          {options('v',TILES,2)}{options('b',EDGES,1)}
          {chat('Consultar esta combinación','Revestimiento de piscina con venecitas Aqua y borde blanco','muestras')}
          <p class="note">Modelos de referencia, sujetos a disponibilidad.</p>
        </div>
      </div>
      <noscript><p>Para cambiar la vista de la pileta, activá JavaScript. Podés consultar por cualquier muestra por WhatsApp.</p></noscript>
    </div></section>'''


def contact(topic=''):
    return f'''<section id="contacto" class="wrap contact-section">
      <div><h2>Pedí un presupuesto de reparación</h2>
      <p>Atendemos en Capital Federal y el Gran Buenos Aires. Contanos de qué material es tu pileta, dónde está y qué cambió. Si tenés una foto, podés adjuntarla en WhatsApp.</p>
      <p class="note">El alcance y el precio dependen de la evaluación del lugar.</p></div>
      <div class="actions">{chat('Consultar por WhatsApp',topic,'contacto')}
      <a class="phone" href="tel:+{C['phone']}">{icon('phone')}{C['display_phone']}</a></div>
    </section>'''


def home():
    common = ['venecitas-despegadas','pintura-pileta-se-descascara','grietas-pileta-de-material']
    services = [
      ('venecitas-sueltas','Venecitas sueltas','Revisamos el paño, la base y las juntas para definir si alcanza con reponer un sector.'),
      ('pintura-suelta','Pintura levantada','Evaluamos las capas anteriores y preparamos la superficie para renovar la terminación.'),
      ('fisura','Grietas y fisuras','Distinguimos daños del revestimiento y señales que requieren una evaluación estructural.'),
    ]
    issues = ''.join(f'''<a class="service-card" href="guias/{slug}/">
      <div class="cover">{photo(photo_id,'../',thumb=True)}<small class="photo-note">{credit(photo_id)}</small></div>
      <div class="card-copy"><h3>{title}</h3><p>{copy}</p><span class="inline-link">Ver opciones de reparación</span></div>
      </a>''' for (photo_id,title,copy),slug in zip(services,common))
    gallery = ''
    for pic,caption in [('escalones','Escalones y playa húmeda'),('pared','Paredes de la pileta'),('pintada','Terminación azul'),('borde','Borde perimetral')]:
        gallery += f'''<figure><a class="gallery-link" data-caption="{caption} · Foto de referencia" href="../assets/piscinas/{pic}.webp">
          {photo(pic,'../',thumb=True)}</a><figcaption>{caption}</figcaption></figure>'''
    more = ['pileta-pierde-agua','de-pintura-a-venecitas','precio-reparacion-piscina']
    return f'''{hero()}
    <section class="section wrap" id="reparaciones">
      {head('¿Qué le pasa a tu pileta?','Reparación y renovación de piscinas de material en CABA y el conurbano bonaerense.')}
      <div class="services-grid">{issues}</div>
      <p class="custom-quote">¿Baja el nivel del agua? <a class="inline-link" href="guias/pileta-pierde-agua/">Ver posibles causas de una pérdida</a></p>
    </section>
    {studio()}
    <section class="section wrap" id="articulos">
      {head('Antes de arreglar la pileta')}
      <div class="guide-grid">{cards(more,'../')}</div>
      <div class="actions"><a class="button secondary" href="guias/">Ver los {len(GUIDES)} artículos de piscinas</a></div>
    </section>
    <section id="terminaciones" class="section pale"><div class="wrap">
      {head('Detalles de terminación','Fotos de referencia del archivo de WEC Piscinas. Tocá una imagen para ampliarla.')}
      <div class="gallery-grid">{gallery}</div>
    </div></section>
    <section class="section faq"><div class="wrap">
      {head('Consultas sobre la reparación')}
      <details><summary>¿Tengo que vaciar la pileta para pedir un presupuesto?</summary>
        <p>Podés consultar con la pileta como está. Si hace falta bajar el nivel o vaciarla, el profesional debe evaluar el terreno, el estado de la estructura y la presencia de agua en el suelo antes de decidirlo.</p></details>
      <details><summary>¿Se puede reparar una parte del revestimiento?</summary>
        <p>Depende de la firmeza de las piezas vecinas y de la base. Si la falla es localizada, se puede estudiar una reposición parcial. También hay que comparar el formato y el color con el material disponible.</p></details>
      <details><summary>¿Cuándo se puede volver a usar la piscina?</summary>
        <p>El plazo para llenar depende del sistema elegido y de las condiciones durante el trabajo. Antes de fijar una fecha conviene distinguir el fin de la reparación, el curado y la puesta en servicio.</p></details>
    </div></section>{contact()}'''


def library():
    categories = ['Todas']+list(dict.fromkeys(a['category'] for a in GUIDES))
    filters = ''.join(f'''<button type="button" class="filter-button" data-category="{cat}" aria-pressed="{str(cat=="Todas").lower()}">
        {cat} <span>{sum(cat in ('Todas',g['category']) for g in GUIDES)}</span></button>''' for cat in categories)
    # Las búsquedas breves deben mostrar primero la guía general de cada problema.
    main_queries = {'agua':'pierde agua', 'pintar':'pintar', 'costo':'cuánto cuesta'}
    grid = ''
    for a in GUIDES:
        terms = ' '.join(['pileta piletas piscina piscinas reparación arreglo',a['title'],a['seo'],a['summary'],a['intro'],a['keyword'],a['terms'],*(k for k,_ in a['sections'])])
        grid += f'''<div class="filter-item" data-category="{a['category']}" data-query="{esc(main_queries.get(a['key'],a['keyword']))}" data-search="{esc(terms)}">
          {cards([a['slug']],'../../')}</div>'''
    return f'''<div class="wrap">
      <header class="page-intro"><h1>Guías para reparar tu piscina</h1>
        <p>Buscá por el problema que ves en tu pileta o por el trabajo que querés hacer.</p></header>
      <section class="guide-library" aria-label="Artículos sobre piscinas">
        <div class="search-box">{icon('search')}<input type="search" id="guide-search" aria-label="Buscar en las guías de piscinas" placeholder="Ej. se caen las venecitas" autocomplete="off"></div>
        <div class="filters" role="group" aria-label="Filtrar por tema">{filters}</div>
        <p class="result-count" aria-live="polite">{len(GUIDES)} artículos</p>
        <div class="guide-grid library-grid">{grid}</div>
        <p class="empty-results" hidden>Probá con otra palabra o <a class="inline-link" href="#contacto">consultanos por tu pileta</a>.</p>
      </section></div>{contact()}'''


def guide(a):
    months = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    year,month,day = map(int,a['published'].split('-'))
    title = esc(a['title'])
    prefix = '../../../'
    toc = sections = ''
    for n,(heading,text) in enumerate(a['sections'],1):
        toc += f'<a href="#parte-{n}">{esc(heading)}</a>'
        paragraphs = ''.join(f"<p>{guide_links(p, a['slug'], INDEX)}</p>" for p in text.split('\n'))
        sections += f'<section id="parte-{n}"><h2>{esc(heading)}</h2>{paragraphs}</section>'
        if n == 2:
            sections += ads(a, prefix)
    source_links = ' · '.join(f'<a href="{esc(SOURCES[key][1])}" target="_blank" rel="noopener noreferrer">{esc(SOURCES[key][0])}</a>' for key in a['sources'])
    more = cards(a['related'],prefix)
    return f'''<div class="wrap reading">
    <article>
      <header class="article-header"><div class="summary">
        <div class="byline"><span class="tag">{a['category']}</span><span>WEC Construcciones · Piscinas</span></div>
        <h1>{title}</h1><p class="article-lead">{esc(a['intro'])}</p>
        <div class="actions">{chat(a['cta'],a['title'],'intro')}
          <a class="button secondary" href="../../#muestras">Ver revestimientos</a></div>
      </div>
      <figure class="article-image">{photo(a['photo'],prefix,main=True)}<figcaption>{credit(a['photo'])}</figcaption></figure></header>
      <div class="article-layout">
        <div class="article-body">
          <p class="meta">Capital Federal y Gran Buenos Aires · <time datetime="{a['published']}">{day} de {months[month-1]} de {year}</time></p>
          {sections}
          <section class="article-checklist"><h2>{esc(a['ask'])}</h2><p>{esc(a['details'])}</p>
            <div class="actions">{chat('Pedir presupuesto por WhatsApp',a['title'],'articulo')}</div>
          </section>
          <p class="reference-note">Para saber más · {source_links}</p>
          <p class="reference-note"><a href="../../">Reparación de piscinas en CABA y GBA</a></p>
        </div>
        <aside class="article-aside"><div class="aside-card">
          <details class="toc" open><summary>En este artículo</summary><nav>{toc}</nav></details>
          <a class="service-reference" href="../../#reparaciones"><small>WEC Construcciones</small>Reparación de piletas</a>
          {chat('Consultar por WhatsApp',a['title'],'lateral')}
        </div></aside>
      </div>
    </article>
    <section class="section pool-related">{head('Otras consultas sobre piscinas')}
      <div class="guide-grid">{more}</div>
      <div class="actions"><a class="inline-link" href="../">Ver los {len(GUIDES)} artículos</a></div>
    </section></div>'''


def build(layout):
    layout('piscinas/', 'Reparación de piscinas en CABA y Gran Buenos Aires',
           'Arreglo de piletas de material en Capital Federal y el conurbano. Venecitas, pintura, bordes, fisuras y pérdidas de agua. Pedí presupuesto por WhatsApp.',
           home(), topic=HOME_TOPIC, image='piscinas/deck')
    layout('piscinas/guias/', 'Arreglos de piletas y revestimientos en Buenos Aires',
           'Consultá las guías de reparación de piscinas de WEC. Encontrá tu problema, conocé qué revisa un profesional y pedí un presupuesto en CABA o GBA.',
           library(), 'CollectionPage', topic=HOME_TOPIC, image='piscinas/venecitas',crumbs=[('Artículos','piscinas/guias/')])
    for a in GUIDES:
        a['alt'] = PHOTOS[a['photo']][2]
        path = 'piscinas/guias/'+a['slug']+'/'
        layout(path,a['seo'],a['description'],guide(a),'Article',a,image='piscinas/'+a['photo'],
               crumbs=[('Artículos','piscinas/guias/'),(a['title'],path)])
