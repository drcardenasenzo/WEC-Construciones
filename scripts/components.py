"""Componentes de la portada, las guías y la calculadora."""
import json
import re
import unicodedata
from html import escape as esc
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
C = json.loads((ROOT / 'site_config.json').read_text())
PRICES = json.loads((ROOT / 'content/prices.json').read_text())
PHOTOS = json.loads((ROOT / 'content/gallery.json').read_text())
TRAVEL = {place: area['km'] for area in PRICES['provincia'] for place in area['partidos']}

PATHS = {
    'calculator':'M6 2h12a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2ZM8 6h8v3H8zM8 13h.1M12 13h.1M16 13h.1M8 16h.1M12 16h.1M16 16v3M8 19h.1M12 19h.1',
    'wa':'M21.5 11.8a9.5 9.5 0 0 1-14 8.4L2 21.7l1.5-5.2a9.5 9.5 0 1 1 18-4.7Z',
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

def price_month():
    return date_label(PRICES['fecha']).split(' de ',1)[1]

def wa(label='Consultar por WhatsApp', context='', placement='content', style='whatsapp'):
    # También al abrir el enlace directamente, sin ejecutar el formulario.
    text = '*WEC · Consulta*\n'
    if context:
        text += '\n*Motivo*\n' + context + '\n'
    text += '```' + '·' * 25 + '```\n\nQuisiera más información y un presupuesto.'
    return f'<a class="button {style} wa-link" data-placement="{placement}" data-topic="{esc(context)}" aria-label="{esc(label or "Consultar por WhatsApp")}" href="https://wa.me/{C["phone"]}?text={quote(text, safe="")}" rel="noopener noreferrer" target="_blank">{icon("wa")}{esc(label)}</a>'

def banner_source(prefix, image):
    path = prefix+'assets/opt/'+image
    return f'<source type="image/avif" srcset="{path}-960.avif 960w, {path}-1536.avif 1536w" sizes="100vw">'

def reading_image(prefix, image, width, sizes, fallback, *, thumb=False):
    """Mantiene la foto original como alternativa para navegadores sin AVIF."""
    small=400 if image.startswith('guias/') else 600
    large=min(960,width)
    path=prefix+'assets/opt/'+image
    variants=f'{path}-{small}.avif {small}w'
    if not thumb and large>small*1.1:
        variants+=f', {path}-{large}.avif {large}w'
    return f'<picture><source type="image/avif" srcset="{variants}" sizes="{sizes}">{fallback}</picture>'


def estimate_link(prefix, label='Calcular presupuesto', style='primary', *, preset=None):
    target='calcular-'+preset if preset else 'presupuesto'
    return f'<a class="button {style}" href="{prefix}#{target}">{icon("calculator")}{label}</a>'

def header(prefix, context=''):
    messages = [('receipt','Presupuestos sin cargo'),('pin','Capital Federal y Gran Buenos Aires'),('tools','Pozos ciegos y biodigestores'),('shield','Más de 10 años en construcción')]
    strip = ''.join(f'<span>{icon(symbol)}{label}</span> ' for symbol,label in messages)
    links = [('Inicio','#inicio'), ('Servicios','#proyectos'), ('Cómo trabajamos','#como-trabajamos'), ('Artículos','guias/'), ('Contacto','#contacto')]
    nav = ''.join(f'<a href="{prefix}{path}">{label}</a>' for label,path in links) + estimate_link(prefix,'Presupuesto','primary header-cta')
    return f"""
    <a class="skip-link" href="#contenido">Saltar al contenido</a>
    <div class="announcement-bar" role="region" aria-label="Avisos">
      <a href="{prefix}#presupuesto" class="offers">
        <span class="ticker"><span>{strip}{strip.replace('<span>', '<span aria-hidden="true">')}</span><span aria-hidden="true">{strip}{strip}</span></span>
      </a>
      <button type="button" class="pause-strip" aria-label="Pausar avisos">Pausar</button>
    </div>
    <header id="header" class="header">
      <div class="wrap header-inner">
        <a href="{prefix}#inicio" class="brand" aria-label="WEC Construcciones, inicio">WEC Construcciones</a>
        <nav class="desktop-nav" aria-label="Principal">{nav}</nav>
        <span class="wa-rest" aria-hidden="true"></span>{wa('',context,'floating','floating')}
        <details class="mobile-nav"><summary aria-label="Menú principal"><i></i><i></i><i></i></summary>
          <nav aria-label="Principal móvil">{nav}</nav>
        </details>
      </div>
    </header>"""

def footer(prefix, context, example=None):
    hint=example or 'Por ejemplo, el pozo se llena cada semana.'
    return f"""
    <footer id="main-footer" class="footer"><div class="wrap">
      <strong>WEC Construcciones</strong>
      <nav aria-label="Al pie"><a href="{prefix}servicios/">Servicios</a><a href="{prefix}trabajos/">Trabajos realizados</a>
      <a href="{prefix}zonas/">Zonas de atención</a><a href="{prefix}guias/">Guías</a>
      <a href="{prefix}piscinas/">Reparación de piscinas</a><a href="{prefix}albanileria/">Albañilería</a><a href="{prefix}informacion/">Términos y privacidad</a></nav>
      <p>© 2026 WEC Construcciones. Todos los derechos reservados.</p>
    </div></footer>
    <dialog class="lightbox" aria-label="Foto de trabajo realizado">
      <button type="button" class="close" aria-label="Cerrar foto">{icon('close')}</button>
      <figure><img alt=""><figcaption></figcaption></figure>
    </dialog>
    <dialog id="consulta" aria-labelledby="consulta-titulo">
      <button type="button" class="close" aria-label="Cerrar consulta">{icon('close')}</button>
      <form id="consulta-form" method="dialog">
        <h2 id="consulta-titulo">Hablemos de tu obra</h2><p id="tema"></p>
        {location_fields('direct')}
        <label>¿Qué necesitás? <small>(opcional)</small><textarea name="detalle" maxlength="600" rows="3" placeholder="{esc(hint)}"></textarea></label>
        <button class="button whatsapp" type="submit">{icon('wa')}Continuar en WhatsApp</button>
        <p class="note">Vas a poder revisar el mensaje antes de enviarlo.</p>
        <a href="{prefix}#presupuesto" class="inline-link">Prefiero calcular el presupuesto</a>
      </form>
    </dialog>"""

def location_fields(key, *, fees=False):
    places = sorted([*TRAVEL, *PRICES['consultar']], key=lambda p:unicodedata.normalize('NFD',p.lower()))
    def option(place, km):
        fee = f' data-fee="{km * PRICES["movilidad_km"]}"' if fees and km is not None else ''
        label = 'CABA (Capital Federal)' if place == 'Capital Federal' else place
        if km is None:
            fee=' data-check-area'
            label += ' · Consultar'
        if place in {'Tigre','San Fernando','Campana','Zárate','Escobar','Ensenada','Berisso','Quilmes','Avellaneda'}:
            fee += ' data-islands'
        return f'<option value="{esc(place)}"{fee}>{esc(label)}</option>'
    options = ''.join(option(place, TRAVEL.get(place)) for place in places)
    if not fees:
        options += option('Otro partido', None)
    return f"""
    <div class="location">
      <div class="zone-field">
        <span class="choice-label" id="{key}-zone">¿Dónde es la obra?</span>
        <select name="zona" aria-labelledby="{key}-zone" required>
          <option value="">Elegí una zona</option>{option('Capital Federal', PRICES['capital'])}
          <option value="Provincia de Buenos Aires">Buenos Aires (PBA)</option>
        </select>
      </div>
      <div hidden class="district">
        <span class="choice-label" id="{key}-district">Partido</span>
        <select name="partido" aria-labelledby="{key}-district" disabled required><option value="">Elegí el partido</option>{options}</select>
      </div>
      <label hidden class="river-access"><input type="checkbox" name="isla" disabled>Es en una isla o hay que llegar por agua</label>
      <p class="place-error" role="alert" hidden></p>
      <div class="person" hidden>
        <label><span class="town-title">Localidad o barrio</span><input name="localidad" autocomplete="section-{key} address-level2" required disabled maxlength="70" pattern=".*\\S.*" placeholder="Tu localidad"></label>
        <label>Tu nombre <small>(opcional)</small><input name="nombre" autocomplete="section-{key} given-name" maxlength="50" placeholder="Nombre"></label>
      </div>
    </div>"""


def price_sources(*keys):
    return ' · '.join(f'<a target="_blank" rel="noopener noreferrer" href="{esc(url)}">{esc(name)}</a>'
                      for name,url in (PRICES['fuentes'][key] for key in keys))


def pipe_rate(key):
    meter = PRICES['metro']
    extra = meter['picado_m2'] * meter['franja'] if key=='cemento' else 0
    return round(meter['primaria'] + meter['zanjeo'] + extra)


def calculator():
    options = [('0','Sin cámara ni equipo'),('septica','Cámara séptica'),
               ('biodigestor','Biodigestor'), ('cemento','Inspección de cemento'),
               ('plastica','Inspección plástica')]
    prices = {**PRICES['camara'], 'biodigestor': PRICES['biodigestor']}
    chambers = ''.join(f'<option value="{value}" data-price="{prices.get(value,0)}">{label}</option>' for value,label in options)
    def pipe(key, title):
        cost = pipe_rate(key)
        return f"""<div class="pipe"><label for="{key}">{title}</label>
          <div class="stepper"><button type="button" data-delta="-1" aria-label="Restar un metro de {key}">−</button>
          <input id="{key}" type="text" enterkeyhint="done" inputmode="decimal" name="{key}" data-price="{cost}" maxlength="18" placeholder="0" autocomplete="off">
          <span>m</span><button type="button" data-delta="1" aria-label="Sumar un metro de {key}">+</button></div></div>"""
    return f"""
    <section id="presupuesto" class="section pale">
      <div class="wrap">
        {''.join(f'<span class="quote-anchor" id="calcular-{name}"></span>' for name in ('biodigestor','camara','tendido','inspeccion','pozo-y-camara'))}
        <div class="section-head"><h2>Calculá tu presupuesto</h2>
          <p>Elegí los trabajos y cargá las medidas de tu proyecto. Vas a ver una referencia de mano de obra en efectivo, sin materiales.</p>
        </div>
        <noscript>Activá JavaScript para calcular o {wa('consultanos por WhatsApp')}.</noscript>
        <form id="quote" hidden data-date="{date.fromisoformat(PRICES['fecha']).strftime('%d/%m/%y')}" data-wells="{esc(json.dumps(PRICES['pozo']))}">
          <div class="quote-items" id="work-items">
            <fieldset class="depth"><legend>Pozo ciego con revestimiento y tapa</legend>
              <label class="omit"><input type="checkbox" name="sinPozo" aria-controls="well-measures">No necesito un pozo nuevo</label>
              <div id="well-measures">
                <div class="well-fields">
                  <label>Profundidad
                    <span class="dimension"><input type="text" enterkeyhint="done" name="profundidad" id="depth" inputmode="decimal" maxlength="18" aria-describedby="depth-hint" autocomplete="off" placeholder="Ej. 4"><span>m</span></span>
                  </label>
                  <label>Diámetro <small>(opcional)</small>
                    <span class="dimension"><input type="text" enterkeyhint="done" name="diametro" inputmode="decimal" maxlength="18" aria-describedby="depth-hint" autocomplete="off" placeholder="{str(PRICES['pozo']['diametro']).replace('.',',')}"><span>m</span></span>
                  </label>
                </div>
                <p class="note" id="depth-hint">Usá el plano, sin abrir ni medir un pozo existente. Si omitís el diámetro usamos {str(PRICES['pozo']['diametro']).replace('.',',')} m solo para estimar. ¿No tenés medidas? {wa('Consultanos','definir la obra sanitaria para mi terreno','depth','inline-link')}.</p>
              </div>
            </fieldset>
            <fieldset><legend>Cámara o biodigestor</legend>
              <div class="work-picker"><span class="choice-label" id="chamber-label">Trabajo a incluir</span>
                <select name="camara" aria-labelledby="chamber-label" aria-describedby="chamber-info">{chambers}</select>
              </div>
              <p class="note" id="chamber-info" aria-live="polite"></p>
            </fieldset>
            <fieldset><legend>Conexión cloacal dentro del lote</legend>
              <p class="note">Sumá solo los tramos nuevos en metros. Podés usar coma o punto. Si conservás los caños, dejá los campos vacíos.</p>
              {pipe('tierra','Sobre tierra')}{pipe('cemento','Bajo piso o cemento')}
            </fieldset>
            <p id="quote-error" role="alert" hidden></p>
            <button class="button primary" type="button" id="compute">{icon('calculator')}Generar presupuesto provisorio</button>
            <button class="clear-measures" type="button" hidden>Limpiar medidas</button>
          </div>
          <div class="receipt" tabindex="-1" role="region" aria-label="Resumen del presupuesto">
            <div class="receipt-head"><h3>Tu presupuesto provisorio</h3>
              <button type="button" class="edit-measures" aria-controls="work-items" hidden>Editar medidas</button>
            </div>
            <div id="quote-intro">
              <p>Primero calculá la mano de obra. Después indicá la zona para sumar el traslado y pedir una cotización por WhatsApp.</p>
              <ul><li>{icon('receipt')}Materiales aparte</li><li>{icon('calculator')}50 % al iniciar y 50 % al terminar</li><li>{icon('tools')}Pozo habitual en hasta 5 días hábiles estimados</li></ul>
              <p class="note">Verificamos el acceso, el terreno y la disponibilidad de cloacas antes de confirmar el sistema, el precio y el plazo.</p>
            </div>
            <div id="quote-output" hidden>
              <div id="lines"></div>
              <div class="total" aria-live="polite" aria-atomic="true"><span id="total-title">Mano de obra</span><output id="total"></output></div>
              <p class="note" id="installments"></p>
              <p class="note" id="scope"></p>
              <div id="customer">
                {location_fields('budget',fees=True)}
                <details class="extra-message"><summary>Agregar un comentario (opcional)</summary>
                  <textarea name="detalle" aria-label="Comentario para WEC" rows="2" maxlength="600" placeholder="Ej. Hay que sellar un pozo viejo."></textarea></details>
                <p class="note" id="estimate-info" role="status" aria-atomic="true"></p>
                <button type="submit" class="button whatsapp">{icon('wa')}Enviar presupuesto por WhatsApp</button>
                <p class="note">Revisá el mensaje en WhatsApp y pedinos la cotización definitiva.</p>
              </div>
            </div>
            <div id="custom-result" hidden><p></p>
              {wa('Consultar estas medidas','un presupuesto con otras medidas','other-depth')}
            </div>
            <p class="note price-date">Referencia del {date_label(PRICES['fecha'])} · <a class="inline-link" href="informacion/#precios" target="_blank" rel="noopener">Fuentes y cálculo</a></p>
          </div>
        </form>
        <p class="custom-quote">Para reparar o sellar un pozo, adaptar una cámara existente o consultar otras medidas, {wa('contanos tu caso','una obra a medida','custom','inline-link')}.</p>
      </div>
    </section>"""


def gallery(prefix=''):
    photos = ''.join(f"""<figure><a class="gallery-link" href="{prefix}assets/{p['file']}" data-caption="{esc(p['caption'])}" aria-label="Ampliar foto de {esc(p['caption'].lower())}">
        <picture><source type="image/avif" srcset="{prefix}assets/opt/{p['file'].removesuffix('.webp')}-600.avif">
        <img src="{prefix}assets/{p['file']}" alt="{esc(p['alt'])}" width="600" height="620" loading="lazy" decoding="async"></picture></a>
        <figcaption>{esc(p['caption'])}</figcaption></figure>""" for p in PHOTOS)
    return f"""<section id="trabajos" class="section gallery-section"><div class="section-head"><h2>Trabajos realizados</h2>
        <p>Fotos reales de pozos y cámaras que construimos en WEC.</p></div><div class="gallery-grid">{photos}</div></section>"""

def contact(prefix, context='', *, preset=None, estimate=True):
    budget=estimate_link(prefix,'Estimar instalación' if preset else 'Calcular presupuesto','secondary',preset=preset) if estimate else ''
    return f"""<section id="contacto" class="contact-section">
      <div><h2>Contanos tu caso</h2>
      <p>Atendemos en Capital Federal, el conurbano bonaerense y alrededores. Indicá dónde es la obra y qué necesitás resolver.</p></div>
      <div class="actions">{wa('Escribinos por WhatsApp',context,'contact')}{budget}</div>
    </section>"""
