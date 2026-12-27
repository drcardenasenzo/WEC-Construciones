"""Componentes de las especialidades de WEC con presupuestos a consultar."""
from html import escape as esc

from components import banner_source, guide_links, date_label, C, icon, wa, location_fields, reading_image
from estudio import carousel as ads
from oficios import reference


def head(title,desc=''):
    return f'<div class="section-head"><h2>{title}</h2>'+ (f'<p>{desc}</p>' if desc else '')+'</div>'


class Especialidad:
    guide_tools = {}
    aliases = {}

    def __init__(self, guides, sources, photos, generated):
        self.guides = guides
        self.sources = sources
        self.photos = photos
        self.generated = generated
        self.index = {a['slug']: a for a in guides}

    def chat(self, label, topic, position, style='whatsapp'):
        return wa(label, topic or self.topic, self.path+'-'+position, style)


    def header(self, prefix,topic):
        items = [('pin','Capital Federal y Gran Buenos Aires'), ('tools',self.service),
                 ('receipt','Presupuestos por WhatsApp'),('tools',self.labels)]
        line = ''.join(f'<span>{icon(symbol)}{label}</span> ' for symbol,label in items)
        links = ''.join(f'<a href="{prefix}{self.path}/{url}">{label}</a>' for label,url in self.nav)
        links += self.chat('Presupuesto',topic,'menu','primary header-cta')
        return f'''<a class="skip-link" href="#contenido">Saltar al contenido</a>
        <div class="announcement-bar" role="region" aria-label="Avisos y teléfono">
          <a class="offers" href="{prefix}{self.path}/#contacto">
            <span class="ticker"><span>{line}{line.replace('<span>', '<span aria-hidden="true">')}</span><span aria-hidden="true">{line}{line}</span></span>
          </a>
          <button class="pause-strip" type="button" aria-label="Pausar avisos">Pausar</button>
          <a class="bar-phone" href="tel:+{C['phone']}">{icon('phone')}{C['display_phone']}</a>
        </div>
        <header id="header" class="header">
          <div class="wrap header-inner">
            <a class="brand" href="{prefix}{self.path}/#inicio">WEC Construcciones<small>{self.label}</small></a>
            <nav class="desktop-nav" aria-label="Principal">{links}</nav>
            <details class="mobile-nav"><summary aria-label="Menú principal"><i></i><i></i><i></i></summary>
              <nav aria-label="Principal móvil">{links}</nav></details>
          </div>
        </header>'''


    def footer(self, prefix,topic,question=None):
        return f'''<footer id="main-footer" class="footer"><div class="wrap">
          <strong>WEC Construcciones · {self.label}</strong>
          <nav aria-label="Al pie"><a href="{prefix}{self.path}/">{self.label}</a>
            <a href="{prefix}{self.path}/servicios/">Servicios</a>
            <a href="{prefix}{self.path}/{self.tool}">{self.tool_name}</a>{'<a href="'+prefix+'piscinas/calculadora/">Calculadora</a>' if self.path=='piscinas' else ''}<a href="{prefix}{self.path}/guias/">Artículos</a>
            <a href="{prefix}zonas/">Zonas de atención</a><a href="{prefix}{self.path}/#contacto">Contacto</a><a href="{prefix}">Pozos y biodigestores</a>
            <a href="{prefix}{self.other[0]}/">{self.other[1]}</a>
          </nav><p>© 2026 WEC Construcciones · Capital Federal y Provincia de Buenos Aires</p>
        </div>{self.chat('', topic, 'flotante', 'floating')}</footer>
        <dialog class="lightbox" aria-label="Vista ampliada"><button type="button" class="close" aria-label="Cerrar foto">{icon('close')}</button>
          <figure><img alt=""><figcaption></figcaption></figure>
        </dialog>
        <dialog id="consulta" aria-labelledby="consulta-titulo">
          <button type="button" class="close" aria-label="Cerrar consulta">{icon('close')}</button>
          <form id="consulta-form" method="dialog">
            <h2 id="consulta-titulo">{self.dialog_title}</h2><p id="tema"></p>
            {location_fields(self.path,fees=False)}
            <label>Contanos qué pasa <small>(opcional)</small><textarea name="detalle" maxlength="600" rows="3" placeholder="{esc(question or self.example)}"></textarea></label>
            <button class="button whatsapp" type="submit">{icon('wa')}Continuar en WhatsApp</button>
            <p class="note">Podés revisar el mensaje y adjuntar fotos en WhatsApp. La web usa tus datos para preparar la consulta en tu dispositivo.</p>
          </form>
        </dialog>'''


    def photo(self, name, prefix, *, main=False, hero=False, thumb=False):
        w,h,alt = self.photos[name]
        src = f'{prefix}assets/{self.path}/{name}'
        load = 'fetchpriority="high"' if main else 'loading="lazy" decoding="async"'
        sizes = '100vw' if hero else '(max-width: 960px) min(92vw, 720px), 560px' if main else '(max-width: 700px) 90vw, 385px'
        if thumb:
            img=f'<img src="{src}-sm.webp" width="{w}" height="{h}" alt="{esc(alt)}" {load}>'
        else:
            img=f'<img src="{src}.webp" srcset="{src}-sm.webp 600w, {src}.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {load}>'
        if hero:
            return img
        return reading_image(prefix,self.path+'/'+name,w,sizes,img,thumb=thumb)


    def credit(self, name):
        return 'Imagen ilustrativa · IA' if name in self.generated else 'Foto de referencia'


    def hero(self):
        html = dots = ''
        for i,(name,title,copy,label,target,topic) in enumerate(self.slides):
            tag = 'h2' if i else 'h1'
            html += f'''<div class="swiper-slide {'current' if not i else ''}" role="group" aria-label="{i+1} de {len(self.slides)}" {'inert' if i else ''}>
                <picture>{banner_source('../',self.path+'/'+name)}{self.photo(name,'../',main=not i,hero=True)}</picture>
                <div class="slide-content">
                  <p class="location-title">{icon('pin')}Capital Federal y Gran Buenos Aires</p>
                  <{tag}>{title}</{tag}><p class="hero-sub">{copy}</p>
                  <div class="actions">{self.chat('Pedir presupuesto',topic,'portada','primary')}<a class="button glass" href="{target}">{label}</a></div>
                </div>
                <small class="photo-note">{self.credit(name)}</small>
              </div>'''
            dots += f'<button type="button" aria-label="Mostrar {title.replace("<br>"," ").lower()}" aria-pressed="{str(not i).lower()}" data-index="{i}"></button>'
        return f'''<section id="inicio" class="swiper-container-hero" aria-roledescription="carrusel" aria-label="{self.service}">
            {html}<button class="slide-control prev" aria-label="Anterior">{icon('left')}</button>
            <button class="slide-control next" aria-label="Siguiente">{icon('right')}</button>
            <div class="slide-nav">{dots}<button class="rotation" aria-label="Pausar fotos del carrusel">Pausar fotos</button></div>
          </section>'''


    def cards(self, slugs, prefix, heading='h3'):
        result = ''
        for slug in slugs:
            a = self.index[slug]
            result += f'''<a class="guide-card" href="{prefix}{self.path}/guias/{slug}/">
              <span class="card-image">{self.photo(a['photo'],prefix,thumb=True)}<small class="photo-note">{self.credit(a['photo'])}</small></span>
              <span class="tag">{a['category']}</span><{heading}>{esc(a['title'])}</{heading}>
              <p>{esc(a['summary'])}</p><span class="inline-link">Leer artículo</span></a>'''
        return result


    def contact(self, topic='', prefix='../'):
        return f'''<section id="contacto" class="wrap contact-section">
          <div><h2>{self.contact_title}</h2>
          <p>Trabajamos en Capital Federal y en la Provincia de Buenos Aires, principalmente en el conurbano y alrededores. {self.contact_copy}</p>
          <p class="note">El alcance y el precio dependen de la evaluación del lugar. <a class="inline-link" href="{prefix}zonas/">Buscá tu barrio o localidad</a>.</p></div>
          <div class="actions">{self.chat('Consultar por WhatsApp',topic,'contacto')}
          <a class="phone" href="tel:+{C['phone']}">{icon('phone')}{C['display_phone']}</a></div>
        </section>'''


    def library(self):
        categories = ['Todas']+list(dict.fromkeys(a['category'] for a in self.guides))
        filters = ''.join(f'''<button type="button" class="filter-button" data-category="{cat}" aria-pressed="{str(cat=="Todas").lower()}">
            {cat} <span>{sum(cat in ('Todas',g['category']) for g in self.guides)}</span></button>''' for cat in categories)
        grid = ''
        for a in self.guides:
            terms = ' '.join([self.terms, 'capital federal provincia de buenos aires caba gba zona norte oeste sur conurbano',a['title'],a['seo'],a['summary'],a['intro'],a['keyword'],a['terms'],*(k for k,_ in a['sections'])])
            extra=f' data-aliases="{esc(self.aliases[a["key"]])}"' if a['key'] in self.aliases else ''
            grid += f'''<div class="filter-item" data-category="{a['category']}" data-query="{esc(self.queries.get(a['key'],a['keyword']))}"{extra} data-search="{esc(terms)}">
              {self.cards([a['slug']],'../../','h2')}</div>'''
        return f'''<div class="wrap">
          <header class="page-intro"><h1>{self.library_title}</h1>
            <p>{self.library_intro}</p></header>
          <section class="guide-library" aria-label="Artículos sobre {self.label.lower()}">
            <div class="search-box">{icon('search')}<input type="search" id="guide-search" aria-label="Buscar en las guías de {self.label.lower()}" placeholder="Ej. {self.search_hint}" autocomplete="off"></div>
            <div class="filters" role="group" aria-label="Filtrar por tema">{filters}</div>
            <p class="result-count" aria-live="polite">{len(self.guides)} artículos</p>
            <div class="guide-grid library-grid">{grid}</div>
            <p class="empty-results" hidden>Probá con otra palabra o <a class="inline-link" href="#contacto">consultanos por WhatsApp</a>.</p>
          </section></div>{self.contact(prefix='../../')}'''


    def guide(self, a):
        date = a.get('modified') or a['published']
        date_prefix = 'Actualizado el ' if date != a['published'] else ''
        title = esc(a['title'])
        lead = esc(a['intro']).replace('al 103 ', 'al <a href="tel:103">103</a> ')
        prefix = '../../../'
        tool, label = self.guide_tools.get(a['slug'], (self.tool, self.tool_link))
        toc = sections = ''
        for n,(heading,text) in enumerate(a['sections'],1):
            toc += f'<a href="#parte-{n}">{esc(heading)}</a>'
            paragraphs = ''.join(f"<p>{guide_links(p, a['slug'], self.index, tool=tool)}</p>" for p in text.split('\n'))
            sections += f'<section id="parte-{n}"><h2>{esc(heading)}</h2>{paragraphs}</section>'
            if n == 2:
                sections += ads(a, prefix)
        source_links = ' · '.join(f'<a href="{esc(self.sources[key][1])}" target="_blank" rel="noopener noreferrer">{esc(self.sources[key][0])}</a>' for key in a['sources'])
        more = self.cards(a['related'],prefix)
        calculator = f'<a class="button secondary" href="../../{tool}">{label}</a>' if a['slug'] in self.guide_tools else ''
        return f'''<div class="wrap reading">
        <article>
          <header class="article-header"><div class="summary">
            <div class="byline"><span class="tag">{a['category']}</span><span>WEC Construcciones · {self.label}</span></div>
            <h1>{title}</h1><p class="article-lead">{lead}</p>
            <div class="actions">{self.chat(a['cta'],a['title'],'intro')}
              <a class="button secondary" href="../../{tool}">{label}</a></div>
          </div>
          <figure class="article-image">{self.photo(a['photo'],prefix,main=True)}<figcaption>{self.credit(a['photo'])}</figcaption></figure></header>
          <div class="article-layout">
            <div class="article-body">
              <p class="meta">Capital Federal y Provincia de Buenos Aires · {date_prefix}<time datetime="{date}">{date_label(date)}</time></p>
              {sections}
              <section class="article-checklist"><h2>{esc(a['ask'])}</h2><p>{esc(a['details'])}</p>
                <div class="actions">{self.chat('Pedir presupuesto por WhatsApp',a['title'],'articulo')}{calculator}</div>
              </section>
              <p class="reference-note">Para saber más · {source_links}</p>
              <p class="reference-note"><a href="../../">{self.service} en CABA y GBA</a> · <a href="../../../zonas/">Buscá tu barrio o localidad</a></p>
            </div>
            <aside class="article-aside"><div class="aside-card">
              <details class="toc" open><summary>En este artículo</summary><nav>{toc}</nav></details>
              {reference(a['slug'])}
              {self.chat('Consultar por WhatsApp',a['title'],'lateral')}
            </div></aside>
          </div>
        </article>
        <section class="section more-guides">{head('Otras consultas sobre '+self.label.lower())}
          <div class="guide-grid">{more}</div>
          <div class="actions"><a class="inline-link" href="../">Ver los {len(self.guides)} artículos</a></div>
        </section></div>'''


    def build(self, layout, home):
        path = self.path+'/'
        layout(path, self.home_title, self.description, home, topic=self.topic, image=path+self.cover)
        layout(path+'guias/', self.search_title, self.search_description, self.library(), 'CollectionPage',
               topic=self.topic, image=path+self.library_cover, crumbs=[('Artículos',path+'guias/')], guides=self.guides)
        for a in self.guides:
            article = dict(a, alt=self.photos[a['photo']][2])
            url = path+'guias/'+a['slug']+'/'
            layout(url,a['seo'],a['description'],self.guide(a),'Article',article,image=path+a['photo'],
                   crumbs=[('Artículos',path+'guias/'),(a['title'],url)])
