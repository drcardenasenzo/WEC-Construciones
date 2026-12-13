"""Portada y guías de reparación de piletas."""
from components import ROOT, icon
from especialidad import Especialidad, head
from guias_piscinas import GUIDES, SOURCES

PHOTOS = {
    'solarium': (1080,720,'Agua acumulada en las baldosas del solárium junto al borde de la pileta'),
    'sarro': (1080,720,'Depósito blanco sobre las venecitas a la altura de la línea de agua'),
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
GENERATED = {'solarium','sarro','skimmer','venecitas','venecitas-sueltas','pintura-suelta','fisura'}
TILES = ['Nature Bali','Aqua','Blanco','Arena','Gris','Verde tornasol','Celeste claro','Niebla celeste',
         'Mix blanco, celeste y azul','Mix celeste y azul','Verde aguamarina','Niebla azul','Piedra Bali']
EDGES = ['Blanco','Marfil','París','Gris','Perla']


class Piscinas(Especialidad):
    label = 'Piscinas'
    path = 'piscinas'
    color = '#1e90ff'
    favicon = 'piscinas/icono'
    cover, library_cover = 'deck','venecitas'
    service = 'Reparación de piscinas'
    topic = 'Reparación de piscinas de material'
    labels = 'Pintura, venecitas y bordes'
    tool, tool_name, tool_link = '#muestras', 'Muestrario', 'Ver revestimientos'
    other = ('albanileria','Albañilería')
    dialog_title = 'Consultá por tu pileta'
    example = 'Por ejemplo, se levantó la pintura de los escalones.'
    contact_title = 'Pedí un presupuesto de reparación'
    contact_copy = 'Contanos de qué material es tu pileta y qué cambió. Podés adjuntar fotos en WhatsApp.'
    home_title = 'Reparación de piscinas en CABA y Gran Buenos Aires'
    description = 'Arreglo de piletas de material en Capital Federal y el conurbano. Venecitas, pintura, bordes, fisuras y pérdidas de agua. Pedí presupuesto por WhatsApp.'
    search_title = 'Arreglos de piletas y revestimientos en Buenos Aires'
    search_description = 'Consultá las guías de reparación de piscinas de WEC. Encontrá tu problema, conocé qué revisa un profesional y pedí un presupuesto en CABA o GBA.'
    library_title = 'Guías para reparar tu piscina'
    library_intro = 'Buscá por el problema que ves en tu pileta o por el trabajo que querés hacer.'
    search_hint = 'se caen las venecitas'
    terms = 'pileta piletas piscina piscinas reparación arreglo'
    queries = {'agua':'pierde agua', 'pintar':'pintar', 'costo':'cuánto cuesta'}
    nav = [('Inicio','#inicio'),('Reparaciones','#reparaciones'),('Revestimientos','#muestras'),
           ('Artículos','guias/'),('Contacto','#contacto')]
    slides = [
        ('deck','Reparación de<br>piscinas','¿Tu pileta pierde agua, se agrietó o perdió venecitas? Evaluamos la reparación y las opciones de terminación.',
         'Ver reparaciones','#reparaciones',topic),
        ('venecitas','Venecitas y<br>revestimientos','Reponemos paños sueltos y renovamos piletas pintadas. Probá colores y bordes en el muestrario.',
         'Probar combinaciones','#muestras','Revestimiento de piscina con venecitas'),
        ('pintada','Pintura para<br>piletas de material','¿Se descascaró la pintura? Antes de repintar, revisamos qué capas se pueden conservar y qué necesita la superficie.',
         'Ver guía de pintura','guias/pintar-pileta-de-material/','Repintado de una pileta de material'),
    ]


site = Piscinas(GUIDES,SOURCES,PHOTOS,GENERATED)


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
          {site.chat('Consultar esta combinación','Revestimiento de piscina con venecitas Aqua y borde blanco','muestras')}
          <p class="note">Modelos de referencia, sujetos a disponibilidad.</p>
        </div>
      </div>
      <noscript><p>Para cambiar la vista de la pileta, activá JavaScript. Podés consultar por cualquier muestra por WhatsApp.</p></noscript>
    </div></section>'''


def home():
    common = ['venecitas-despegadas','pintura-pileta-se-descascara','grietas-pileta-de-material']
    services = [
      ('venecitas-sueltas','Venecitas sueltas','Revisamos el paño, la base y las juntas para definir si alcanza con reponer un sector.'),
      ('pintura-suelta','Pintura levantada','Evaluamos las capas anteriores y preparamos la superficie para renovar la terminación.'),
      ('fisura','Grietas y fisuras','Distinguimos daños del revestimiento y señales que requieren una evaluación estructural.'),
    ]
    issues = ''.join(f'''<a class="service-card" href="guias/{slug}/">
      <div class="cover">{site.photo(photo_id,'../',thumb=True)}<small class="photo-note">{site.credit(photo_id)}</small></div>
      <div class="card-copy"><h3>{title}</h3><p>{copy}</p><span class="inline-link">Ver opciones de reparación</span></div>
      </a>''' for (photo_id,title,copy),slug in zip(services,common))
    gallery = ''
    for pic,caption in [('escalones','Escalones y playa húmeda'),('pared','Paredes de la pileta'),('pintada','Terminación azul'),('borde','Borde perimetral')]:
        gallery += f'''<figure><a class="gallery-link" data-caption="{caption} · Foto de referencia" href="../assets/piscinas/{pic}.webp">
          {site.photo(pic,'../',thumb=True)}</a><figcaption>{caption}</figcaption></figure>'''
    more = ['pileta-pierde-agua','de-pintura-a-venecitas','precio-reparacion-piscina']
    return f'''{site.hero()}
    <section class="section wrap" id="reparaciones">
      {head('¿Qué le pasa a tu pileta?','Reparación y renovación de piscinas de material en CABA y el conurbano bonaerense.')}
      <div class="services-grid">{issues}</div>
      <p class="custom-quote">¿Baja el nivel del agua? <a class="inline-link" href="guias/pileta-pierde-agua/">Ver posibles causas de una pérdida</a></p>
    </section>
    {studio()}
    <section class="section wrap" id="articulos">
      {head('Antes de arreglar la pileta')}
      <div class="guide-grid">{site.cards(more,'../')}</div>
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
    </div></section>{site.contact()}'''
