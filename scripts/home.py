"""Portada WEC. Carrusel, tarjetas, proceso y galería original."""
from components import C, ROOT, banner_source, icon, wa, estimate_link, calculator, gallery, contact
from services import SERVICES
import re

SLIDES = [
    ('pozos', 'Pozos ciegos y<br>biodigestores', 'Construcción, reparación y sellado de pozos. <br>Instalación de biodigestores y cámaras sépticas.', estimate_link(''), 'pozos ciegos y biodigestores'),
    ('biodigestores', 'Instalación de<br>biodigestores', 'Te ayudamos a elegir el equipo según el uso de tu casa y las condiciones del terreno.', '<a class="button primary" href="servicios/biodigestores/">Ver instalación</a>', 'instalar un biodigestor'),
    ('camaras', 'Cámaras sépticas<br>y conexiones', 'Calculá el costo de la cámara y los metros de cañería sobre tierra o cemento.', estimate_link(''), 'cámaras sépticas y conexiones')
]

SERVICE_PHOTOS = {
    'pozos-ciegos': ('pozo-revestido','Pozo revestido con ladrillos','Construimos pozos nuevos y evaluamos si conviene reparar, reconstruir o sellar el que ya tenés.'),
    'biodigestores': ('biodigestores-sm','Biodigestor antes de instalarlo','Evaluamos el terreno, instalamos el equipo y planificamos la salida del agua tratada.'),
    'camaras-septicas': ('camaras-sm','Cámara y cañería en un jardín','Instalación y reemplazo de cámaras sépticas. Evaluamos los accesos y las conexiones de tu vivienda.'),
    'evaluacion-de-pozos': ('pozos-sm','Revestimiento de un pozo','Revisamos qué cambió y evaluamos cómo resolver el problema de tu pozo.')
}

def carousel():
    slides, dots = '', ''
    for i, (image, title, desc, cta, topic) in enumerate(SLIDES):
        tag = 'h2' if i else 'h1'
        mobile = ('<source media="(max-width: 700px)" type="image/avif" srcset="assets/opt/pozos-vertical-760.avif">'
                  '<source media="(max-width: 700px)" srcset="assets/pozos-vertical.webp">') if not i else ''
        slides += f"""
        <div class="swiper-slide {image} {'current' if not i else ''}" role="group" aria-label="{i+1} de 3" {'inert' if i else ''}>
            <picture>{mobile}{banner_source("",image)}<img src="assets/{image}.webp" srcset="assets/{image}-sm.webp 960w, assets/{image}.webp 1881w" sizes="100vw" alt="" width="1881" height="836" fetchpriority="{'low' if i else 'high'}"></picture>
            <div class="slide-content">
              <p class="location-title">{icon('pin')}Capital Federal y Gran Buenos Aires</p>
              <{tag}>{title}</{tag}>
              <p class="hero-sub">{desc}</p>
              <div class="actions">{cta}{wa("Consultar por WhatsApp",topic,"hero","glass")}</div>
            </div>
        </div>"""
        slide_label = title.replace('<br>', ' ').lower()
        dots += f'<button aria-label="Mostrar {slide_label}" aria-pressed="{str(not i).lower()}" data-index="{i}"></button>'
    return f"""
    <section id="inicio" class="swiper-container-hero" aria-label="Servicios destacados" aria-roledescription="carrusel">
        {slides}
        <button class="slide-control prev" aria-label="Servicio anterior">{icon('left')}</button>
        <button class="slide-control next" aria-label="Servicio siguiente">{icon('right')}</button>
        <div class="slide-nav">{dots}<button class="rotation" aria-label="Pausar fotos del carrusel">Pausar fotos</button></div>
    </section>"""

PROJECT_IDS = {'pozos-ciegos':2, 'biodigestores':1, 'camaras-septicas':3, 'evaluacion-de-pozos':4}

def service_cards(prefix='', home=False):
    result = ''
    heading = 'h3' if home else 'h2'
    for key, (image, alt, caption) in SERVICE_PHOTOS.items():
        if home and key=='evaluacion-de-pozos':
            continue
        result += f"""<a class="service-card {key}" id="project-{PROJECT_IDS[key]}" href="{prefix}servicios/{key}/">
          <div class="cover"><picture><source type="image/avif" srcset="{prefix}assets/opt/{image.removesuffix('-sm')}-600.avif">
          <img width="720" height="450" src="{prefix}assets/{image}.webp" alt="Ilustración de {alt.lower()}" loading="lazy" decoding="async"></picture></div>
          <div class="card-copy"><{heading}>{SERVICES[key]['short']}</{heading}><p>{caption}</p><span class="inline-link">Ver servicio</span></div>
        </a>"""
    return f'<div class="services-grid {"four" if not home else ""}">{result}</div>'

def home(cards, guide_count):
    steps = [
        ('receipt', 'Presupuesto', 'Calculá un valor inicial o consultanos por WhatsApp. Te pedimos los datos del lugar y del trabajo.'),
        ('pin', 'Evaluación', 'Revisamos el terreno y el acceso. Confirmamos el alcance, los materiales y el precio por escrito.'),
        ('tools', 'Inicio de obra', 'Coordinamos la entrega de materiales y la fecha de inicio. Al empezar, abonás el 50 % en efectivo.'),
        ('shield', 'Entrega', 'Revisamos juntos el trabajo terminado. En ese momento abonás el 50 % restante.')
    ]
    process = ''.join(f'<article>{icon(symbol)}<h3>{i}. {title}</h3><p>{desc}</p></article>' for i,(symbol,title,desc) in enumerate(steps,1))
    questions = [
        ('¿Cuánto cuesta hacer un pozo ciego?', 'El precio depende de la profundidad que requiere la obra, la cámara y las superficies del recorrido de los caños. En la <a href="#presupuesto">calculadora</a> podés ingresar las medidas de tu proyecto y ver cuánto se suma por traslado.'),
        ('¿El presupuesto incluye materiales?', 'Los valores publicados corresponden a mano de obra en efectivo y, si corresponde, traslado. Te indicamos qué comprar en el corralón. El retiro de tierra, el volquete y la reposición del piso se acuerdan por separado.'),
        ('¿Cuánto tarda la obra?', 'Para un pozo ciego típico estimamos hasta cinco días hábiles. Confirmamos el plazo según el terreno, el acceso, el clima y el trabajo acordado.'),
        ('¿Qué garantía tiene el pozo?', 'Ofrecemos 10 años de garantía por defectos estructurales de los pozos que construimos. Consultá el <a href="informacion/#garantia">alcance y las condiciones</a>.'),
        ('¿Se puede reparar un pozo viejo?', 'Depende del estado de las paredes, el cierre y el suelo. Podemos evaluar si conviene repararlo, reconstruirlo o <a href="guias/anular-pozo-ciego/">anular el pozo en desuso</a>.'),
        ('¿Atienden en toda la provincia de Buenos Aires?', 'Trabajamos en Capital Federal, el conurbano y localidades cercanas. Para La Plata y Exaltación de la Cruz, por ejemplo, se estima un adicional por traslado. Consultá las <a href="zonas/">zonas de atención</a>.')
    ]
    faq = ''.join(f'<details name="faq"><summary>{q}</summary><div><p>{a}</p></div></details>' for q,a in questions)
    map_frame=re.search(r'<iframe src="https://www.google.com/maps/.*?</iframe>',(ROOT/'templates/home-original.txt').read_text())[0]
    return f"""
    {carousel()}
    <section id="proyectos" class="section"><div class="wrap">
        <div class="section-head"><h2>Conocé nuestros servicios</h2></div>
        {service_cards(home=True)}
        <p class="custom-quote">¿Tu pozo se llena seguido o se hundió el piso? <a class="inline-link" href="servicios/evaluacion-de-pozos/">Ver reparación y sellado</a></p>
        <div class="actions work-choices"><a class="button secondary" href="servicios/">Ver todos los servicios sanitarios</a></div>
    </div></section>
    {calculator()}
    <section id="como-trabajamos" class="section wrap">
      <div class="section-head"><h2>Así trabajamos</h2></div>
      <div class="process-grid four">{process}</div>
    </section>
    <div class="pale"><div class="wrap">{gallery()}</div></div>
    <section id="articulos" class="section wrap">
        <div class="section-head"><h2>¿Qué le pasa a tu pozo?</h2>
            <p>Encontrá respuestas según lo que estás viendo en tu casa.</p></div>
        <div class="guide-grid">{cards}</div>
        <div class="actions"><a href="guias/" class="button primary">Ver los {guide_count} artículos</a></div>
    </section>
    <section class="faq section pale">
        <div class="section-head"><h2>Preguntas frecuentes</h2></div>
        <div class="wrap">{faq}</div>
    </section>
    <div class="wrap">
        <section id="sobre-nosotros" class="about"><img src="assets/wec.webp" alt="WEC Construcciones" width="440" height="412" loading="lazy">
          <div><h2>Somos WEC Construcciones</h2>
          <p>Somos una empresa familiar con más de 10 años de experiencia en construcción. Trabajamos en Capital Federal y el Gran Buenos Aires, con base de atención en la zona de Moreno y José C. Paz. <a class="inline-link" href="zonas/">Buscá tu barrio o localidad</a>.</p>
          <p>Antes de iniciar la obra acordamos con vos qué incluye el trabajo, qué materiales vas a necesitar y cuánto tiempo va a llevar.</p></div>
          <div class="map">{map_frame}</div>
        </section>
        {contact('', 'Pozos ciegos y biodigestores')}
    </div>"""
