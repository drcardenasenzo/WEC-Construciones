"""Publicidad propia de Cárdenas & Asociados, para las guías y las páginas de consulta."""
from html import escape
from urllib.parse import quote, urlencode

from components import icon


DOMAIN = 'www.cardenasyasociados.com.ar'
PHONE = '5491131166233'
DISPLAY_PHONE = '11 3116-6233'
NAME = 'Cárdenas & Asociados'
NOTICES = {
    'obra': 'Contrato de obra',
    'institucional': 'Institucional',
    'areas': 'Áreas de práctica',
    'contacto': 'Contacto breve',
}
AREAS = {
    'Familia': 'servicios/derecho-de-familia/',
    'Sucesiones': 'servicios/sucesiones/',
    'Laboral': 'laboral-trabajadores/',
    'Contratos y deudas': 'patrimonial/',
    'Defensa del consumidor': 'defensa-consumidor/',
}
EXTERNAL = 'target="_blank" rel="sponsored noopener noreferrer"'


def first_notice(article):
    """El tema elige el aviso inicial, sin cambiar el orden de los controles."""
    if 'notice' in article:
        return article['notice']
    slug = article['slug']
    if article['category'] == 'Precios y obra' or slug in {
        'pozo-ciego-desmoronado', 'precio-instalacion-biodigestor', 'precio-camara-septica',
        'reemplazar-pozo-por-biodigestor', 'pozo-antiguo-durante-obra',
        'construir-sobre-pozo-ciego', 'agregar-bano-pozo-ciego', 'anular-pozo-ciego',
    }:
        return 'obra'
    if article['category'] == 'Sistemas sanitarios' or slug in {
        'comprar-casa-pozo-ciego', 'comprar-biodigestor-antes-instalar',
        'llego-cloaca-que-hacer-pozo', 'casa-fin-semana-sistema-sanitario',
        'biodigestor-o-camara-septica', 'camara-septica-pvc-o-cemento',
    }:
        return 'areas'
    if article['category'] == 'Problemas' or slug in {
        'camara-septica-llena', 'biodigestor-mal-olor', 'biodigestor-rebalsa',
    }:
        return 'contacto'
    return 'institucional'


def contact_card():
    return '\r\n'.join([
        'BEGIN:VCARD', 'VERSION:3.0', f'N:;{NAME};;;', f'FN:{NAME}', f'ORG:{NAME}',
        'TITLE:Estudio jurídico en CABA', f'TEL;TYPE=CELL,VOICE:+{PHONE}',
        f'EMAIL;TYPE=WORK:info@{DOMAIN.removeprefix("www.")}', f'URL:https://{DOMAIN}/',
        'END:VCARD', '',
    ])


def notice(article, key, current, prefix):
    campaign = 'articulos'
    if article['slug'].startswith('zonas-'): campaign = 'zonas'
    if article['slug'].startswith('servicio-'): campaign = 'servicios'
    if article['slug']=='piscinas-calculadora': campaign = 'calculadoras'
    origin = 'el artículo' if campaign=='articulos' else 'la página'
    query = escape(urlencode(dict(utm_source='wec', utm_medium='referral',
                                  utm_campaign=campaign, utm_content=key+'_'+article['slug'])))

    def link(label, style, path=''):
        return f'<a class="cya-{style}" href="https://{DOMAIN}/{path}?{query}" {EXTERNAL}>{label}</a>'

    message = (f'Hola, me contacto con {NAME} por la publicidad «{NOTICES[key]}» que vi en {origin} '
               f'«{article["title"]}» de WEC Construcciones. Quisiera hacer una consulta jurídica.')
    chat = (f'<a class="cya-chat" href="https://wa.me/{PHONE}?text={quote(message, safe="")}" {EXTERNAL} '
            f'aria-label="WhatsApp de {escape(NAME)} al {DISPLAY_PHONE}">{icon("wa")}{DISPLAY_PHONE}</a>')
    save = f'''<a class="cya-save" href="{prefix}assets/estudio/contacto.vcf" download="Cardenas-y-Asociados.vcf"
        aria-label="Guardar contacto de Cárdenas y Asociados"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24"
        fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M3 20a7 7 0 0114 0M10 3a4 4 0 1 1 0 8 4 4 0 0 1 0-8ZM19 8v6m-3-3h6"/></svg>Guardar contacto</a>'''
    logo = f'<img src="{prefix}assets/estudio/logo.webp" width="56" height="56" alt="" loading="lazy" decoding="async">'
    brand = link(logo + f'<span><b>{escape(NAME)}</b><small>Estudio jurídico · CABA</small></span>', 'brand')
    site = link(DOMAIN, 'web')
    if key == 'obra':
        heading = link('¿Vas a firmar un contrato de obra?', 'title', 'patrimonial/')
        content = f'''{brand}
          <div>{heading}<div class="cya-copy">Consultá con un abogado sobre el anticipo, los plazos de entrega y cómo dejar por escrito los trabajos adicionales.</div></div>
          <div class="cya-actions">{site}{save}{chat}</div>'''
    elif key == 'institucional':
        heading = link('Abogados en la Ciudad de Buenos Aires', 'title')
        content = f'''<img class="cya-sky" src="{prefix}assets/estudio/puerto-madero.webp" width="900" height="612" alt="" loading="lazy" decoding="async">
          {brand}<div>{heading}<div class="cya-copy">Familia, sucesiones, derecho laboral y contratos.</div></div>
          <div class="cya-actions">{site}{chat}</div>'''
    elif key == 'areas':
        links = ''.join(link(label, 'area', path) for label, path in AREAS.items())
        content = f'''{brand}
          <div><div class="cya-title">¿En qué podemos asesorarte?</div><div class="cya-links">{links}</div></div>
          <div class="cya-actions">{site}{save}{chat}</div>'''
    else:
        heading = link('¿Necesitás un abogado?', 'title')
        content = f'''{brand}<div>{heading}{site}</div><div class="cya-actions">{chat}{save}</div>'''
    state = 'aria-hidden="false"' if key == current else 'aria-hidden="true" inert'
    return f'''<div class="cya-notice" data-notice="{key}" id="aviso-{key}" role="group" aria-label="{NOTICES[key]}" {state}>
          {content}
        </div>'''


def carousel(article, prefix='../../'):
    current = first_notice(article)
    dots = ''.join(
        f'<button type="button" aria-label="Ver aviso de {label.lower()}" aria-controls="aviso-{key}" '
        f'aria-pressed="{str(key == current).lower()}"></button>' for key, label in NOTICES.items()
    )
    notices = '\n        '.join(notice(article, key, current, prefix) for key in NOTICES)
    return f'''<div id="publicidad" class="cya" role="region" aria-roledescription="carrusel"
        aria-label="Publicidad de Cárdenas y Asociados" data-nosnippet>
      <div class="cya-bar">
        <span>Publicidad</span>
        <div class="cya-dots" role="group" aria-label="Elegir anuncio">{dots}</div>
        <button type="button" class="cya-pause" aria-label="Pausar anuncios">Pausar</button>
      </div>
      <div class="cya-stage">
        {notices}
      </div>
    </div>'''
