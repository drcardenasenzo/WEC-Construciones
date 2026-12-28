"""Portada de albañilería y calculadora de superficies."""
from components import PRICES, price_month
from especialidad import Especialidad, head
from guias_albanileria import GUIDES, SOURCES

PHOTOS = {
    'ladrillos': (1536,1024,'Cuchara de albañil y mezcla fresca sobre una hilada de ladrillos'),
    'patio': (1536,1024,'Patio de baldosas claras con pared de ladrillo visto y galería'),
    'humedad': (1080,720,'Pintura descascarada y manchas de humedad junto al zócalo'),
    'revoque': (1536,1024,'Terminación del revoque con llana junto a una pared de ladrillos'),
    'grieta': (1080,720,'Fisura diagonal que parte de la esquina de una ventana'),
    'piso': (1080,720,'Colocación de porcelanato con adhesivo sobre la carpeta'),
    'ceramicos': (1080,720,'Dos baldosas levantadas en la unión entre las piezas'),
    'bano': (1536,1024,'Ducha con mampara, piso cerámico y revestimiento de pared verde'),
    'terraza': (1080,720,'Charco junto al desagüe en una terraza de baldosas rojas'),
    'marco': (1080,720,'Vano de una puerta con el borde de ladrillo a la vista'),
    'terraza-presupuesto': (612,408,'Baldosas rojas y agua acumulada cerca de una rejilla en una terraza transitable'),
    'revoque-metro': (612,408,'Revoque grueso y terminación fina junto a ladrillos a la vista'),
    'ceramicos-retiro': (612,408,'Piso de un living con parte de los cerámicos retirados y restos de adhesivo'),
    'contrapiso-patio': (612,408,'Carpeta de cemento en un patio con rejilla y regla de albañil'),
    'pared-medianera': (612,408,'Mancha de humedad que baja desde la parte superior de la medianera de un patio'),
    'pintura-humedad': (960,538,'Pintura verde con ampollas y desprendimientos sobre un zócalo de madera'),
    'bano-cuatro': (960,538,'Muestras de cerámicos y cinta métrica en un baño con azulejos celestes'),
    'moho-esquina': (612,408,'Manchas oscuras en el encuentro de dos paredes con el techo de un dormitorio'),
    'placas-antihumedad': (960,538,'Placas decorativas blancas junto a una pared con manchas y revoque dañado sobre el zócalo'),
    'bano-sin-romper': (960,538,'Baño con azulejos antiguos y dos muestras de revestimiento sobre la mesada'),
}


class Albanileria(Especialidad):
    path = 'albanileria'
    label = 'Albañilería'
    color = '#10594f'
    favicon = 'favicon'
    cover, library_cover = 'ladrillos','revoque'
    service = topic = 'Albañilería general'
    labels = 'Paredes, pisos y reformas'
    tool, tool_name, tool_link = '#medidas', 'Medidas', 'Calcular superficie'
    guide_tools = {
        **dict.fromkeys(('reformar-bano','precio-reforma-bano-4-m2','azulejos-flojos-bano','renovar-bano-sin-sacar-azulejos'),
                        ('#medir-ceramico','Estimar cerámicos de pared')),
        **dict.fromkeys(('precio-revoque-por-metro-cuadrado','revoque-se-desprende','tapar-canaleta-plomeria'),
                        ('#medir-revoque','Estimar revoque')),
        'precio-colocacion-porcelanato': ('#medir-porcelanato','Estimar porcelanato'),
    }
    other = ('piscinas','Piscinas')
    dialog_title = 'Consultá por tu obra'
    example = 'Por ejemplo, hay humedad en el comedor y se desprendió el revoque.'
    contact_title = 'Pedí un presupuesto de albañilería'
    contact_copy = 'Indicá el barrio o la localidad, qué necesitás hacer y las medidas, si las conocés. En WhatsApp podés sumar fotos del ambiente y del detalle.'
    home_title = 'Albañil en Zona Oeste, CABA y Gran Buenos Aires'
    description = 'Albañilería en Moreno, Zona Oeste, Capital Federal y Gran Buenos Aires. Revoques, pisos, humedad y reformas de baños. Pedí presupuesto por WhatsApp.'
    search_title = 'Guías de albañilería, arreglos y reformas en Buenos Aires'
    search_description = 'Humedad, grietas, pisos sueltos y otras consultas de albañilería en Capital Federal y Provincia de Buenos Aires. Qué revisar antes de pedir un presupuesto.'
    library_title = 'Guías de albañilería y reformas'
    library_intro = 'Buscá el problema que ves en casa o el trabajo que querés presupuestar.'
    search_hint = 'se levantó el piso'
    terms = 'albañil albañiles albañilería general reparación reparaciones arreglos arreglar casa obra vivienda'
    queries = {'humedad':'humedad en la pared', 'piso':'se levantó el piso', 'precio':'precio albañil', 'grieta':'grieta',
               'revoque':'revoque', 'baño':'reforma de baño', 'patio':'patio'}
    nav = [('Inicio','#inicio'),('Trabajos','#reparaciones'),('Medidas','#medidas'),
           ('Artículos','guias/'),('Contacto','#contacto')]
    slides = [
        ('ladrillos','Albañilería<br>general','Desde reparar un revoque hasta levantar una pared. Contanos qué necesitás hacer en tu casa.',
         'Ver trabajos','#reparaciones',topic),
        ('patio','Pisos y patios','¿Se levantaron las baldosas o queda agua cuando llueve? Revisamos la base y las pendientes antes de colocar el piso.',
         'Calcular superficie','#medidas','Reparación de pisos y patios'),
        ('bano','Reformas<br>de baños','Cambio de bañera por ducha, renovación de pisos y revestimientos. Consultá qué incluye cada etapa.',
         'Ver guía de reformas','guias/reformar-bano/','Reforma de baño'),
    ]


site = Albanileria(GUIDES,SOURCES,PHOTOS,set(PHOTOS))


def measure():
    kinds = [('revoque','Revoque grueso y fino a la cal'),('ceramico','Cerámicos de pared'),('porcelanato','Porcelanato en piso interior'),('patio','Piso exterior de hormigón')]
    short = {'revoque':'Revoque a la cal', 'ceramico':'Cerámicos de pared', 'porcelanato':'Porcelanato interior', 'patio':'Hormigón exterior'}
    items = ''.join(f'<option value="{label}" data-trade="{key}" data-range="{low},{high}">{short[key]}</option>'
                    for key,label in kinds for low,high in [PRICES['albanileria'][key]])
    return f'''<section class="section pale" id="medidas"><div class="wrap">
    {''.join(f'<span class="quote-anchor" id="medir-{key}"></span>' for key,label in kinds)}
    {head('¿Cuántos metros cuadrados tiene tu obra?', 'Cargá las dos medidas para estimar el costo de la mano de obra. Podés pedir un presupuesto por WhatsApp.')}
    <div class="measure">
      <div class="measure-photo">
        {site.photo('revoque','../')}
        <small class="photo-note">{site.credit('revoque')}</small>
      </div>
      <form id="surface" data-date="{price_month()}" hidden>
        <div class="trade-select"><span class="choice-label" id="work-label">Trabajo a consultar</span>
          <select name="trabajo" aria-labelledby="work-label" aria-describedby="selected-work">{items}</select>
        </div>
        <p class="note" id="selected-work"></p>
        <div class="dimensions">
          <label>Ancho (m)<input name="ancho" id="ancho" inputmode="decimal" aria-describedby="measure-hint" placeholder="Ej. 3,5" maxlength="18" autocomplete="off"></label>
          <label><span id="second-label">Alto (m)</span><input name="segunda" id="segunda" inputmode="decimal" aria-describedby="measure-hint" placeholder="Ej. 2,6" maxlength="18" autocomplete="off"></label>
        </div>
        <p id="measure-hint" class="measure-hint" role="status"></p>
        <div class="surface-result">
          <span>Superficie aproximada</span>
          <output for="ancho segunda" aria-live="polite">— m²</output>
        </div>
        <div class="surface-cost" hidden aria-live="polite">
          <span>Mano de obra estimada</span><strong></strong>
          <small>Referencia de {price_month()}. Materiales, traslado, retiro y preparación aparte. Los trabajos chicos pueden tener un mínimo. <a href="../informacion/#precios-albanileria" target="_blank" rel="noopener">Ver fuentes</a></small>
        </div>
        <p class="note">Se toma una cara rectangular, sin descontar aberturas ni sumar recortes. Confirmamos el precio al evaluar la obra.</p>
        {site.chat('Consultar sin medidas',site.topic,'medidas')}
        <button type="button" class="clear-measures" hidden>Limpiar medidas</button>
      </form>
      <noscript>Si tenés medidas aproximadas, podés incluirlas en tu consulta. {site.chat('Consultar por WhatsApp',site.topic,'medidas')}</noscript>
    </div></div></section>'''


def home():
    services = [
      ('humedad','Humedad en paredes','Manchas junto al zócalo, pintura que se infla o revoque que se desprende.','humedad-en-la-pared'),
      ('grieta','Grietas y fisuras','Qué revisar si una rajadura cruza la pared o vuelve a abrirse cerca de una ventana.','grietas-en-paredes'),
      ('piso','Pisos y revestimientos','Qué incluye la colocación de cerámicos y cuánto influye retirar el piso anterior.','precio-colocacion-ceramicos'),
      ('marco','Paredes y aberturas','Divisiones interiores, cierre de puertas y terminaciones después de una reforma.','levantar-pared-interior'),
      ('terraza','Patios y terrazas','Qué revisar antes de pedir un presupuesto para impermeabilizar una terraza transitable.','precio-impermeabilizar-terraza'),
      ('bano','Baños y duchas','Qué conviene definir antes de cambiar los revestimientos o reemplazar la bañera.','reformar-bano'),
    ]
    cards = ''.join(f'''<a class="service-card" href="guias/{slug}/">
      <div class="cover">{site.photo(pic,'../',thumb=True)}<small class="photo-note">{site.credit(pic)}</small></div>
      <div class="card-copy"><h3>{title}</h3><p>{text}</p><span class="inline-link">Ver el caso</span></div>
    </a>''' for pic,title,text,slug in services)
    topics = ['precio-albanil','precio-revoque-por-metro-cuadrado','precio-contrapiso-y-carpeta']
    gallery = ''.join(f'''<figure><a class="gallery-link" data-caption="{title} · Imagen ilustrativa · IA" href="../assets/albanileria/{pic}.webp">
        {site.photo(pic,'../',thumb=True)}</a><figcaption>{title}</figcaption></figure>'''
        for pic,title in [('ladrillos','Mampostería'),('revoque','Revoques'),('bano','Duchas'),('patio','Pisos de exterior')])
    return f'''{site.hero()}
    <section id="reparaciones" class="section wrap">
      {head('¿Qué necesitás arreglar o renovar?', 'Trabajos de albañilería en casas, departamentos y PH de Moreno, Zona Oeste, Capital Federal y el resto del Gran Buenos Aires.')}
      <div class="services-grid">{cards}</div>
      <div class="actions work-contact"><a class="button secondary" href="servicios/">Ver todos los trabajos</a>{site.chat('Consultar por otro trabajo',site.topic,'trabajos')}</div>
    </section>
    {measure()}
    <section class="section wrap" id="articulos">
      {head('Antes de pedir un presupuesto')}
      <div class="guide-grid">{site.cards(topics,'../')}</div>
      <div class="actions"><a class="button secondary" href="guias/">Ver los {len(GUIDES)} artículos de albañilería</a></div>
    </section>
    <section class="section pale" id="terminaciones"><div class="wrap">
      {head('Ideas de terminación','Imágenes ilustrativas generadas con IA. Tocá una para ampliarla.')}
      <div class="gallery-grid">{gallery}</div>
    </div></section>
    <section class="section faq"><div class="wrap">
      {head('Consultas sobre la obra')}
      <details name="faq"><summary>¿Puedo consultar por un arreglo chico?</summary>
        <p>Sí. Contanos qué parte está afectada y en qué barrio o localidad está la obra. Una foto general ayuda a distinguir un arreglo puntual de un trabajo que requiere revisar el resto del ambiente.</p></details>
      <details name="faq"><summary>¿Necesito saber los metros exactos?</summary>
        <p>Podés consultar sin medidas. Si ya conocés el ancho y el alto de una pared o el largo y el ancho del piso, la <a href="#medidas">calculadora de superficie</a> te permite incluirlos en el mensaje.</p></details>
      <details name="faq"><summary>¿Qué debería incluir el presupuesto?</summary>
        <p>Conviene distinguir la mano de obra, los materiales, la protección de los ambientes y el retiro de escombros. Si hay que coordinar con otros oficios, acordá qué parte toma cada uno y en qué estado se entrega el sector.</p></details>
      <details name="faq"><summary>¿Cómo pido una visita de un albañil en Zona Oeste?</summary>
        <p>Si la obra está en Moreno, Merlo, Ituzaingó o Morón, elegí Provincia de Buenos Aires y tu partido. En el mensaje, agregá la localidad y contanos si hay que pasar materiales por una escalera, un pasillo o un ambiente habitado. Con esos datos podemos evaluar el acceso y coordinar la visita según disponibilidad.</p></details>
      <details name="faq"><summary>¿Puedo consultar desde Capital Federal u otra zona del conurbano?</summary>
        <p>Sí. En CABA indicá el barrio y, si es un edificio, los horarios de obra y las condiciones de ingreso. Para otras localidades bonaerenses, elegí el partido y consultá por la cobertura antes de coordinar.</p></details>
    </div></section>{site.contact()}'''
