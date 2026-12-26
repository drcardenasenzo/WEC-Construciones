"""Componentes de la portada, las guías y la calculadora."""
import json
import re
import unicodedata
from html import escape as esc
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
C = json.loads((ROOT / 'site_config.json').read_text())
PRICES = json.loads((ROOT / 'content/prices.json').read_text())
PHOTOS = json.loads((ROOT / 'content/gallery.json').read_text())
TRAVEL = {place: area['traslado'] for area in PRICES['provincia'] for place in area['partidos']}

PATHS = {
    'calculator':'M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2ZM8 6h8v3H8zM8 13h.1M12 13h.1M16 13h.1M8 16h.1M12 16h.1M16 16v3M8 19h.1M12 19h.1',
    'wa':'M21.5 11.8a9.5 9.5 0 0 1-14 8.4L2 21.7l1.5-5.2a9.5 9.5 0 1 1 18-4.7Z',
    'phone':'M6.7 2.8 9 7.4q.45 1-.35 1.65L7 10.5q2.15 4.5 6.55 6.55l1.5-1.65q.7-.8 1.65-.35l4.5 2.15q.85.4.7 1.35c-.45 2.1-2.6 3.55-5 3.15C9.4 20.5 3.55 14.8 2.2 7.4c-.48-2.8 1.2-4.95 3.3-5.3q.85-.15 1.2.7Z',
    'pin':'M20 10c0 5.8-8 12-8 12S4 15.8 4 10a8 8 0 1 1 16 0ZM15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0Z',
    'shield':'M12 2 3.5 5v6q0 7.5 8.5 11 8.5-3.5 8.5-11V5L12 2ZM8 12l2.7 2.7 5.3-5.4',
    'receipt':'M9 5H5a1 1 0 0 0-1 1v15a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1V6a1 1 0 0 0-1-1h-4M9 3h6v4H9zM8 11h8M8 15h8M8 18h4',
    'left':'m15 5-7 7 7 7', 'right':'m9 5 7 7-7 7',
    'close':'m6 6 12 12M6 18 18 6',
    'search':'M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0ZM16 16l6 6',
    'tools':'M14.5 6.5a6 6 0 0 0-8-4l4 4-4 4-4-4a6 6 0 0 0 7.4 8L17 21.6a3.2 3.2 0 0 0 4.6-4.5l-7.2-7.2a6 6 0 0 0 .1-3.4Z',
}

def icon(name):
    phone = '<path d="M7.3 6.9q1-1 1.9.1l1.1 2.5q.2.5-1 1.5.9 2 3.9 3.5l1.1-1.3q.3-.3.8-.1l2.4 1.1c.5.3.2 1.6-.6 2.3q-1.5 1.4-4.7-.1-3.6-1.5-5.5-5.4-.95-2.5.6-4.1Z" fill="currentColor" stroke="none"/>' if name=='wa' else ''
    return f'<svg width="24" height="24" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{PATHS[name]}"/>{phone}</svg>'

def money(value):
    return '$' + format(value, ',').replace(',', '.')

def guide_links(body, slug, guides, *, tool=None):
    """Admite otras guías registradas y la herramienta de la especialidad."""
    def link(match):
        label, target = match.groups()
        if target == tool:
            return f'<a href="../../{tool}">{label}</a>'
        if target not in guides or target == slug:
            raise ValueError(f'Enlace inválido en {slug}: {target}')
        return f'<a href="../{target}/">{label}</a>'
    return re.sub(r'\[([^\]]+)\]\((#?[a-z0-9-]+)\)', link, esc(body))

def date_label(value):
    months = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    year,month,day = map(int,value.split('-'))
    return f'{day} de {months[month-1]} de {year}'

def wa(label='Consultar por WhatsApp', context='', placement='content', style='whatsapp'):
    text = 'Hola, me contacto desde la página web de WEC. ' + ('Mi consulta es sobre «' + context + '».' if context else 'Me gustaría consultar por una obra.')
    return f'<a class="button {style} wa-link" data-placement="{placement}" data-topic="{esc(context)}" aria-label="{esc(label or "Consultar por WhatsApp")}" href="https://wa.me/{C["phone"]}?text={quote(text, safe="")}" rel="noopener noreferrer" target="_blank">{icon("wa")}{esc(label)}</a>'

def estimate_link(prefix, label='Calcular presupuesto', style='primary'):
    return f'<a class="button {style}" href="{prefix}#presupuesto">{icon("calculator")}{label}</a>'

def header(prefix):
    messages = [('receipt','Presupuestos sin cargo'),('pin','Capital Federal y Gran Buenos Aires'),('tools','Pozos ciegos y biodigestores'),('shield','Más de 10 años en construcción')]
    strip = ''.join(f'<span>{icon(symbol)}{label}</span>' for symbol,label in messages)
    links = [('Inicio','#inicio'), ('Servicios','#proyectos'), ('Cómo trabajamos','#como-trabajamos'), ('Artículos','guias/'), ('Contacto','#contacto')]
    nav = ''.join(f'<a href="{prefix}{path}">{label}</a>' for label,path in links) + estimate_link(prefix,'Presupuesto','primary header-cta')
    return f"""
    <a class="skip-link" href="#contenido">Saltar al contenido</a>
    <div class="announcement-bar">
      <a href="{prefix}#presupuesto" class="offers" aria-label="Presupuestos sin cargo en Capital Federal y Gran Buenos Aires">
        <span class="ticker" aria-hidden="true"><span>{strip}{strip}</span><span>{strip}{strip}</span></span>
      </a>
      <button type="button" class="pause-strip" aria-label="Pausar avisos">Pausar</button>
      <a class="bar-phone" href="tel:+{C['phone']}">{icon('phone')}{C['display_phone']}</a>
    </div>
    <header id="header" class="header">
      <div class="wrap header-inner">
        <a href="{prefix}#inicio" class="brand" aria-label="WEC Construcciones, inicio">WEC Construcciones</a>
        <nav class="desktop-nav" aria-label="Principal">{nav}</nav>
        <details class="mobile-nav"><summary aria-label="Menú principal"><i></i><i></i><i></i></summary>
          <nav aria-label="Principal móvil">{nav}</nav>
        </details>
      </div>
    </header>"""

def footer(prefix, context):
    return f"""
    <footer id="main-footer" class="footer"><div class="wrap">
      <strong>WEC Construcciones</strong>
      <nav aria-label="Al pie"><a href="{prefix}servicios/">Servicios</a><a href="{prefix}trabajos/">Trabajos realizados</a>
      <a href="{prefix}zonas/">Zonas de atención</a><a href="{prefix}guias/">Guías</a><a href="{prefix}informacion/">Términos y privacidad</a></nav>
      <p>© 2026 WEC Construcciones. Todos los derechos reservados.</p>
    </div></footer>
    {wa('', context,'floating','floating')}
    <dialog class="lightbox" aria-label="Foto de trabajo realizado">
      <button type="button" class="close" aria-label="Cerrar foto">{icon('close')}</button>
      <figure><img alt=""><figcaption></figcaption></figure>
    </dialog>
    <dialog id="consulta" aria-labelledby="consulta-titulo">
      <button type="button" class="close" aria-label="Cerrar consulta">{icon('close')}</button>
      <form id="consulta-form" method="dialog">
        <h2 id="consulta-titulo">Hablemos de tu obra</h2><p id="tema"></p>
        {location_fields('direct')}
        <label>¿Qué necesitás? <small>(opcional)</small><textarea name="detalle" maxlength="600" rows="3" placeholder="Por ejemplo, el pozo se llena cada semana."></textarea></label>
        <button class="button whatsapp" type="submit">{icon('wa')}Continuar en WhatsApp</button>
        <p class="note">Vas a poder revisar el mensaje antes de enviarlo.</p>
        <a href="{prefix}#presupuesto" class="inline-link">Prefiero calcular el presupuesto</a>
      </form>
    </dialog>"""

def location_fields(key, *, fees=True):
    places = sorted(TRAVEL, key=lambda p:unicodedata.normalize('NFD',p.lower()))
    def fee(amount):
        return f' data-fee="{amount}"' if fees else ''
    options = ''.join(f'<option value="{esc(place)}"{fee(TRAVEL[place])}>{esc(place)}</option>' for place in places)
    return f"""
    <div class="location">
      <label>¿Dónde es la obra?
        <select name="zona" required>
          <option value="">Elegí una zona</option><option value="Capital Federal"{fee(PRICES['capital'])}>Capital Federal (CABA)</option>
          <option value="Provincia de Buenos Aires">Provincia de Buenos Aires</option>
        </select>
      </label>
      <label hidden class="district">Partido
        <select name="partido" disabled required><option value="">Elegí el partido</option>{options}</select>
      </label>
      <div class="person" hidden>
        <label><span class="town-title">Localidad o barrio</span><input name="localidad" autocomplete="section-{key} address-level2" required disabled maxlength="70" pattern=".*\\S.*" placeholder="Tu localidad"></label>
        <label>Tu nombre <small>(opcional)</small><input name="nombre" autocomplete="section-{key} given-name" maxlength="50" placeholder="Nombre"></label>
      </div>
    </div>"""

def calculator():
    def group():
        items = ''
        for value,name in [('0','Sin cámara'),('chica','0,5 × 0,5 m'),('grande','1 × 1 m')]:
            amount = PRICES['camara'].get(value, 0)
            items += f"""<label class="choice"><input type="radio" name="camara" value="{value}" data-price="{amount}" {'checked' if value == '0' else ''}>
                <span>{name}</span></label>"""
        return f'<fieldset><legend>Cámara séptica</legend><p class="note">Las medidas son ejemplos de cotización. Un profesional define el <a class="inline-link" href="guias/precio-camara-septica/">volumen y las dimensiones de la cámara</a> para tu vivienda.</p><div class="choices">{items}</div></fieldset>'
    def pipe(key, title):
        return f"""<div class="pipe"><label for="{key}">{title}</label>
          <div class="stepper"><button type="button" data-delta="-1" aria-label="Restar un metro de {key}">−</button>
          <input id="{key}" type="text" inputmode="decimal" name="{key}" data-price="{PRICES['metro'][key]}" maxlength="8" placeholder="0" autocomplete="off">
          <span>m</span><button type="button" data-delta="1" aria-label="Sumar un metro de {key}">+</button></div></div>"""
    notice = '<strong>Valores de prueba.</strong> ' if PRICES['prueba'] else ''
    return f"""
    <section id="presupuesto" class="section pale">
      <div class="wrap">
        <div class="section-head"><h2>Calculá tu presupuesto</h2>
          <p>{notice}Estimá la mano de obra en efectivo. Los materiales se pagan aparte.</p>
        </div>
        <noscript>Activá JavaScript para calcular o {wa('consultanos por WhatsApp')}.</noscript>
        <form id="quote" hidden data-demo="{int(PRICES['prueba'])}" data-wells="{esc(json.dumps(PRICES['pozo']))}">
          <div class="quote-items">
            <fieldset class="depth"><legend>Profundidad del pozo ciego</legend>
              <label for="depth">Metros indicados para tu obra</label>
              <div class="dimension"><input type="text" name="profundidad" id="depth" inputmode="decimal" maxlength="8" aria-describedby="depth-hint" autocomplete="off" placeholder="Ingresá la profundidad"><span>m</span></div>
              <p class="note" id="depth-hint">Usá la medida de tu proyecto. Si todavía no la conocés, {wa('consultá con WEC','definir la profundidad para mi terreno','depth','inline-link')}. No abras ni midas un pozo existente.</p>
              <label class="omit"><input type="checkbox" name="sinPozo">Solo necesito cámara o conexiones</label>
            </fieldset>
            {group()}
            <fieldset><legend>Conexión entre el pozo y la cámara</legend>
              <p class="note">Ingresá los metros de cada tramo. Si no necesitás caños, dejá los campos vacíos.</p>
              {pipe('tierra','Sobre tierra')}{pipe('cemento','Cemento u otro piso')}
            </fieldset>
            <p role="alert" id="quote-error" hidden></p>
            <button class="button primary" type="button" id="compute">{icon('calculator')}Generar presupuesto provisorio</button>
          </div>
          <div class="receipt" tabindex="-1" role="region" aria-label="Resumen del presupuesto">
            <h3>Tu presupuesto provisorio</h3>
            <div id="quote-intro">
              <p>Completá las medidas para ver una estimación de la mano de obra. Después podés sumar el traslado según tu zona.</p>
              <ul><li>{icon('receipt')}Materiales aparte</li><li>{icon('calculator')}50 % al iniciar y 50 % al terminar</li><li>{icon('tools')}Hasta 5 días hábiles estimados</li></ul>
              <p class="note">Antes de confirmar el precio y el plazo, revisamos el terreno, el acceso y las tareas que requiere tu obra.</p>
            </div>
            <div id="quote-output" hidden>
              <div id="lines"></div>
              <div class="total" aria-live="polite" aria-atomic="true"><span id="total-title">Mano de obra</span><output id="total"></output></div>
              <p class="note" id="installments"></p>
              <div id="customer">
                {location_fields('budget')}
                <details class="extra-message"><summary>Agregar un comentario (opcional)</summary>
                  <textarea name="detalle" aria-label="Comentario para WEC" rows="2" maxlength="600" placeholder="Ej. Hay que sellar un pozo viejo."></textarea></details>
                <p class="note" id="estimate-info"></p>
                <button type="submit" class="button whatsapp">{icon('wa')}Enviar presupuesto por WhatsApp</button>
                <p class="note">Revisá el mensaje en WhatsApp y pedinos la cotización definitiva.</p>
              </div>
            </div>
            <div id="custom-result" hidden><p></p>
              {wa('Consultar estas medidas','un presupuesto con otras medidas','other-depth')}
            </div>
          </div>
        </form>
        <p class="custom-quote">¿Necesitás reparar o sellar un pozo, instalar un biodigestor o usar otras medidas? {wa('Consultá tu caso','una obra a medida','custom','inline-link')}</p>
      </div>
    </section>"""


def gallery(prefix=''):
    photos = ''.join(f"""<figure><a class="gallery-link" href="{prefix}assets/{p['file']}" data-caption="{esc(p['caption'])}" aria-label="Ampliar foto de {esc(p['caption'].lower())}">
        <img src="{prefix}assets/{p['file']}" alt="{esc(p['alt'])}" width="600" height="620" loading="lazy" decoding="async"></a>
        <figcaption>{esc(p['caption'])}</figcaption></figure>""" for p in PHOTOS)
    return f"""<section id="trabajos" class="section gallery-section"><div class="section-head"><h2>Trabajos realizados</h2>
        <p>Fotos reales de pozos y cámaras que construimos en WEC.</p></div><div class="gallery-grid">{photos}</div></section>"""

def contact(prefix, context=''):
    return f"""<section id="contacto" class="contact-section">
      <div><h2>Contanos tu caso</h2>
      <p>Atendemos en Capital Federal, el conurbano bonaerense y alrededores. Indicá dónde es la obra y qué necesitás resolver.</p>
      <a href="tel:+{C['phone']}" class="phone">{icon('phone')}{C['display_phone']}</a></div>
      <div class="actions">{wa('Escribinos por WhatsApp',context,'contact')}{estimate_link(prefix,'Calcular presupuesto','secondary')}</div>
    </section>"""
