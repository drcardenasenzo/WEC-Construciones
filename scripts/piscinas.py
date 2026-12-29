"""Portada y guías de reparación de piletas."""
from components import ROOT
from oficios import POOL_ESTIMATE
from especialidad import Especialidad, head
from guias_piscinas import GUIDES, SOURCES

PHOTOS = {
    'solarium': (1080,720,'Agua acumulada en las baldosas del solárium junto al borde de la pileta'),
    'sarro': (1080,720,'Depósito blanco sobre las venecitas a la altura de la línea de agua'),
    'skimmer': (1000,667,'Nivel del agua por debajo de la boca del skimmer de una pileta'),
    'deck': (1540,886,'Pileta junto a un deck de madera con reflejos en el agua'),
    'agua': (1600,900,'Piscina rectangular con agua turquesa y borde claro en un jardín'),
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
    'renovar-solarium': (864,576,'Baldosas atérmicas claras y desagüe lineal junto al borde de una pileta'),
    'color-venecitas': (864,576,'Muestras de venecitas blancas, azules y verdes al lado del agua'),
    'pastina-piscina': (960,538,'Juntas claras entre venecitas azules en la curva del fondo de una piscina'),
    'pileta-arena': (960,538,'Escalones pintados de color arena en una pileta con agua turquesa'),
    'cambio-pintura': (864,576,'Pintura azul gastada sobre una capa celeste en una pileta de material'),
    'pintar-borde-atermico': (960,538,'Película de pintura levantada en el canto de una baldosa atérmica junto al agua'),
    'porcelanato-piscina': (960,538,'Muestra de porcelanato gris y plancha de venecitas azules junto a una escalera sumergida'),
    'pintar-venecitas': (960,538,'Detalle de mosaicos de vidrio azules con restos de una capa de pintura que se desprende'),
    'epoxi-pileta': (960,538,'Dos envases de distinto tamaño y un rodillo sobre una mesa al lado de una pileta pintada'),
    'luz-pileta': (960,538,'Nivel del agua a la altura de una luminaria empotrada en la pared celeste de una pileta'),
    'membrana-piscina': (960,538,'Esquina de una pileta vacía con una reparación gris en la base y pintura celeste desgastada'),
    'repastinado-sector': (960,540,'Juntas desgastadas entre las venecitas azules de la pared junto al escalón'),
    'retorno-pileta': (960,540,'Agua a la altura de la boquilla blanca de retorno en la pared de la pileta'),
    'costo-impermeabilizacion': (960,540,'Pileta vacía con pintura azul y sectores de la base descubiertos'),
    'venecitas-agua': (960,540,'Huecos en la guarda de venecitas azules junto a la línea de agua'),
}
GENERATED = {'solarium','sarro','skimmer','venecitas','venecitas-sueltas','pintura-suelta','fisura',
             'renovar-solarium','color-venecitas','cambio-pintura','pastina-piscina','pileta-arena',
             'pintar-borde-atermico','porcelanato-piscina','pintar-venecitas','epoxi-pileta','luz-pileta','membrana-piscina',
             'repastinado-sector','retorno-pileta','costo-impermeabilizacion','venecitas-agua'}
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
    tool, tool_name, tool_link = '#muestras', 'Muestrario', 'Probar venecitas y bordes'
    guide_tools = {
        **dict.fromkeys(POOL_ESTIMATE, ('calculadora/', 'Estimar mano de obra')),
        'pintura-epoxi-pileta-de-cemento': ('calculadora/', 'Estimar pintura estándar'),
        'cuando-llenar-piscina-reparada': ('guias/pintura-pileta-se-descascara/', 'Se levantó la pintura'),
        'precio-repastinado-venecitas-pileta': ('servicios/reparacion-venecitas-y-pastina/', 'Ver qué incluye el arreglo'),
        'pileta-pierde-agua-por-retorno': ('servicios/perdidas-de-agua/', 'Cómo se revisa la pérdida'),
        'precio-impermeabilizar-pileta': ('servicios/impermeabilizacion-piscinas/', 'Ver qué incluye el trabajo'),
        'reponer-venecitas-sin-vaciar-pileta': ('guias/venecitas-despegadas/', 'Por qué se despegan'),
    }
    other = ('albanileria','Albañilería')
    dialog_title = 'Consultá por tu pileta'
    example = 'Por ejemplo, se levantó la pintura de los escalones.'
    contact_title = 'Pedí un presupuesto de reparación'
    contact_copy = 'Indicá la localidad, las medidas aproximadas y si la pileta está pintada o tiene venecitas. En WhatsApp podés sumar una foto general y otra del sector a reparar.'
    home_title = 'Reparación de piletas de material en CABA y GBA'
    description = 'Arreglo de piscinas en Capital Federal y Gran Buenos Aires. Consultá por pérdidas de agua, grietas, pintura, venecitas y bordes. Pedí presupuesto por WhatsApp.'
    search_title = 'Arreglos de piletas y revestimientos en Buenos Aires'
    search_description = 'Consultá las guías de reparación de piscinas de WEC. Encontrá tu problema, conocé qué revisa un profesional y pedí un presupuesto en CABA o GBA.'
    library_title = 'Guías para reparar tu piscina'
    library_intro = 'Buscá por el problema que ves en tu pileta o por el trabajo que querés hacer.'
    search_hint = 'se caen las venecitas'
    terms = 'pileta piletas piscina piscinas reparación arreglo'
    aliases = {
        'repastinar':'cuánto cuesta repastinar una pileta|precio repastinado pileta|empastinar venecitas',
        'retorno':'pierde por el retorno|se frena en la boquilla|pierde por el jet',
        'precioImper':'precio impermeabilizar piscina|cuánto sale impermeabilizar una pileta',
        'sinVaciar':'pegar venecitas bajo el agua|pegar venecitas sin vaciar la pileta|reparar con la pileta llena',
        'llenar':'cuánto tiempo después de pintar la pileta se puede llenar|después de pintar la pileta cuándo llenar',
        'pinturaEpoxi':'epoxi sobre pileta pintada|pintura epoxi sobre caucho|pintura epoxi para piscinas',
        'pintarBorde':'cómo pintar bordes de pileta|pintar baldosas atérmicas',
        'pintarVidrio':'pintura para venecitas piletas|pintar venecitas piscina|pintar venecitas pileta',
        'membrana':'poner membrana líquida en pileta|membrana para piscina de cemento',
    }
    queries = {'agua':'pierde agua', 'pintar':'pintar', 'costo':'cuánto cuesta'}
    nav = [('Inicio','#inicio'),('Reparaciones','#reparaciones'),('Revestimientos','#muestras'),
           ('Artículos','guias/'),('Contacto','#contacto')]
    slides = [
        ('deck','Reparación de<br>piscinas','¿Tu pileta pierde agua, se agrietó o perdió venecitas? Evaluamos la reparación y las opciones de terminación.',
         'Probar venecitas y bordes','#muestras',topic),
        ('venecitas','Venecitas y<br>revestimientos','Reponemos paños sueltos y renovamos piletas pintadas. Probá colores y bordes en el muestrario.',
         'Ver el muestrario','#muestras','Revestimiento de piscina con venecitas'),
        ('pintada','Pintura para<br>piletas de material','¿Se descascaró la pintura? Antes de repintar, revisamos qué capas se pueden conservar y qué necesita la superficie.',
         'Ver qué incluye el pintado','guias/precio-pintar-pileta/','Repintado de una pileta de material'),
    ]


site = Piscinas(GUIDES,SOURCES,PHOTOS,GENERATED)


def options(code, labels, selected):
    tile = code == 'v'
    kind = 'revestimiento' if tile else 'borde'
    rows = ''
    for i,label in enumerate(labels,1):
        name = 'Venecitas '+label if tile and label!='Piedra Bali' else label
        rows += f'''<button type="button" data-name="{name}" aria-label="{name}" title="{name}" aria-pressed="{str(i==selected).lower()}" tabindex="{0 if i==selected else -1}">
          <img src="../assets/opt/muestras/{code}{i}.webp" data-texture="../assets/piscinas/muestras/{code}{i}.webp" loading="lazy" alt="" width="144" height="144"><span>{label}</span>
        </button>'''
    return f'''<div class="samples" data-choice="{kind}">
      <div class="sample-head"><h3 id="{kind}">{'Revestimiento' if tile else 'Borde atérmico'}</h3>
        <span class="finish">{labels[selected-1]}</span>
      </div><div class="swatches" role="group" aria-labelledby="{kind}">{rows}</div>
    </div>'''


def studio():
    preview = (ROOT/'templates/piscina.svg').read_text()
    return f'''<section class="section pale" id="muestras"><div class="wrap">
      {head('Combiná venecitas y bordes','Elegí las muestras para verlas en la pileta.')}
      <div class="studio">
        <figure class="preview">
          <div class="pool-views" role="group" aria-label="Vista del muestrario" hidden>
            <button type="button" aria-pressed="true">Pileta completa</button>
            <button type="button" aria-pressed="false">Detalle del borde</button>
          </div>
          {preview}
          <figcaption><strong aria-live="polite" id="selection">Venecitas Aqua · Borde blanco</strong>
          Simulación de color. El tono real puede variar.</figcaption>
        </figure>
        <div class="selector">
          {options('v',TILES,2)}{options('b',EDGES,1)}
          {site.chat('Consultar esta combinación','Revestimiento de piscina con venecitas Aqua y borde blanco','muestras')}
          <p class="note">Modelos sujetos a disponibilidad. <a class="inline-link" href="calculadora/">Calcular pintura y venecitas</a></p>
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
    for pic,caption in [('escalones','Escalones integrados'),('pared','Paredes de la pileta'),('pintada','Terminación azul'),('borde','Borde perimetral')]:
        gallery += f'''<figure><a class="gallery-link" data-caption="{caption} · Foto de referencia" href="../assets/piscinas/{pic}.webp">
          {site.photo(pic,'../',thumb=True)}</a><figcaption>{caption}</figcaption></figure>'''
    more = ['precio-reparacion-piscina','elegir-color-venecitas-pileta','precio-renovar-solarium-pileta']
    return f'''{site.hero()}
    <section class="section wrap" id="reparaciones">
      {head('¿Qué le pasa a tu pileta?','Arreglo de piletas de material en Capital Federal y el conurbano bonaerense. Elegí el problema para ver qué se revisa antes de presupuestar.')}
      <div class="services-grid">{issues}</div>
      <div class="actions work-choices">
        <a class="button secondary" href="servicios/">Ver todas las reparaciones</a>
        <a class="button primary" href="calculadora/">Calcular pintura y venecitas</a>
      </div>
      <p class="custom-quote">¿Baja el nivel del agua? <a class="inline-link" href="guias/pileta-pierde-agua/">Ver posibles causas de una pérdida</a></p>
    </section>
    {studio()}
    <section class="section wrap" id="articulos">
      {head('Antes de arreglar la pileta')}
      <div class="guide-grid">{site.cards(more,'../')}</div>
      <div class="actions"><a class="button secondary" href="guias/">Ver los {len(GUIDES)} artículos de piscinas</a></div>
    </section>
    <section id="terminaciones" class="section pale"><div class="wrap">
      {head('Detalles de terminación','Fotos de referencia del archivo de WEC Piscinas. Tocá una foto para ampliarla.')}
      <div class="gallery-grid">{gallery}</div>
    </div></section>
    <section class="section faq"><div class="wrap">
      {head('Consultas sobre la reparación')}
      <details name="faq"><summary>¿Cómo pido presupuesto si mi pileta pierde agua?</summary>
        <p>Contanos desde cuándo baja el nivel y si notaste algún cambio cuando funciona el filtro. Si la pérdida coincide con el filtrado, conviene <a href="guias/pierde-agua-al-filtrar/">evaluar el circuito de agua</a> antes de presupuestar un arreglo del revestimiento.</p></details>
      <details name="faq"><summary>¿Se puede renovar una pileta pintada con venecitas?</summary>
        <p>Depende del estado de la base. Para comparar las opciones, podés consultar <a href="guias/precio-pintar-pileta/">qué incluye el precio del pintado</a> y <a href="guias/de-pintura-a-venecitas/">qué cambia al pasar a venecitas</a>. Con el muestrario podés elegir una combinación y enviarla junto con tu consulta.</p></details>
      <details name="faq"><summary>¿Tengo que vaciar la pileta para pedir un presupuesto?</summary>
        <p>Podés consultar con la pileta como está. Si hace falta bajar el nivel o vaciarla, el profesional debe evaluar el terreno, el estado de la estructura y la presencia de agua en el suelo antes de decidirlo.</p></details>
      <details name="faq"><summary>¿Se puede reparar una parte del revestimiento?</summary>
        <p>Depende de la firmeza de las piezas vecinas y de la base. Si la falla es localizada, se puede estudiar una reposición parcial. También hay que comparar el formato y el color con el material disponible.</p></details>
      <details name="faq"><summary>¿Cuándo se puede volver a usar la piscina?</summary>
        <p>El plazo para llenar depende del sistema elegido y de las condiciones durante el trabajo. Antes de fijar una fecha conviene distinguir el fin de la reparación, el curado y la puesta en servicio.</p></details>
    </div></section>{site.contact()}'''
