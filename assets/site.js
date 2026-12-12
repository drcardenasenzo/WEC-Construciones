'use strict';

// El HTML generado contiene los precios de content/prices.json.
// Usamos importes en pesos y longitudes en décimas para evitar errores de redondeo.
function calculate({well, chamber, pipes, travel}) {
  const lines = [];
  if (well.price) lines.push(['Pozo ciego de ' + well.label, well.price]);
  if (chamber.price) lines.push(['Cámara de ' + chamber.label, chamber.price]);
  for (const {meters, label, price} of pipes) {
    if (!Number.isFinite(meters) || meters < 0 || Math.abs(10 * meters - Math.round(10 * meters)) > 1e-7) return null;
    if (meters) lines.push([meters.toLocaleString('es-AR') + ' m ' + label, Math.round(10 * meters) * price / 10]);
  }
  const labor = lines.reduce((sum, [,price]) => sum + price, 0);
  if (!Number.isSafeInteger(labor) || !Number.isSafeInteger(labor + (travel || 0))) return null;
  if (labor && travel !== null) lines.push(['Traslado',travel]);
  const total = labor ? labor + (travel || 0) : 0;
  return {lines, total, labor, advance: total / 2};
}

function money(value) {
  return '$' + new Intl.NumberFormat('es-AR', {maximumFractionDigits:2}).format(value);
}

function message({name, place, description, topic, estimate, demo}) {
  const parts = ['Hola, me contacto desde la página web de WEC Construcciones.' + (name ? ' Soy ' + name + '.' : ''), 'La obra es en ' + place + '.'];
  if (estimate) {
    parts.push('', 'Mi presupuesto provisorio' + (demo ? ' (valores de prueba)' : '') + ' es de ' + money(estimate.total) + ' en efectivo.',
      ...estimate.lines.map(([label, price]) => '• ' + label + ' — ' + money(price)),
      'Materiales aparte. 50 % al iniciar y 50 % al finalizar (' + money(estimate.advance) + ' cada pago).',
      'Plazo estimado de hasta 5 días hábiles, sujeto a evaluación.');
  } else if (topic) {
    parts.push('Consulto por «' + topic + '».');
  }
  if (description) parts.push(description);
  parts.push('', 'Me gustaría conversar sobre mi caso, obtener más información y pedirles un presupuesto definitivo.');
  return parts.join('\n');
}

if (typeof module !== 'undefined') module.exports = {calculate, message};
if (typeof document !== 'undefined') (() => {
  const $ = (selector, root=document) => root.querySelector(selector);
  const $$ = (selector, root=document) => [...root.querySelectorAll(selector)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const quote = $('#quote');
  const modal = $('#consulta');
  const direct = $('#consulta-form');
  const menu = $('.mobile-nav');
  const links = $$('.wa-link');
  let topic = '', placement = 'form', quoteEdited = false;

  function track(source) {
    if (typeof window.gtag !== 'function') return;
    window.gtag('event', 'whatsapp_click', {link_placement: source, page_path: location.pathname});
    if (window.wecConversion) window.gtag('event', 'conversion', {send_to:window.wecConversion, value:1, currency:'ARS'});
  }

  function syncLocation(form) {
    const {zona, partido, localidad} = form.elements;
    const provincial = zona.value === 'Provincia de Buenos Aires';
    $('.district',form).hidden = partido.disabled = !provincial;
    $('.person',form).hidden = localidad.disabled = !zona.value;
    $('.town-title',form).textContent = provincial ? 'Localidad' : 'Barrio';
    localidad.placeholder = provincial ? 'Ej. Paso del Rey' : 'Ej. Villa Devoto';
  }

  function locationInfo(form) {
    const {zona, partido, localidad} = form.elements;
    const select = partido.disabled ? zona : partido;
    const fee = select.selectedOptions[0]?.dataset.fee;
    const place = [localidad.value.trim(), partido.disabled ? '' : partido.value, zona.value]
      .filter((value, index, all) => value && all.indexOf(value) === index).join(', ');
    return {place, travel: fee == null ? null : Number(fee)};
  }

  function offer() {
    const option = field => {
      const input = $('input[name="' + field + '"]:checked',quote);
      return {price: Number(input.dataset.price), label: input.nextElementSibling.firstChild.textContent};
    };
    const pipes = $$('.pipe input',quote).map(input => ({
      meters: input.valueAsNumber, price: Number(input.dataset.price),
      label: input.name === 'tierra' ? 'sobre tierra' : 'sobre cemento u otro piso'
    }));
    const {travel} = locationInfo(quote);
    return calculate({well:option('pozo'), chamber:option('camara'), pipes, travel});
  }

  function renderQuote() {
    const result = offer();
    const {travel} = locationInfo(quote);
    const rows = $('#lines');
    rows.replaceChildren();
    if (result?.labor) {
      for (const [label, price] of result.lines) {
        const row = document.createElement('div');
        const name = document.createElement('span');
        const amount = document.createElement('strong');
        name.textContent = label;
        amount.textContent = price ? money(price) : 'Sin cargo';
        row.append(name,amount);
        rows.append(row);
      }
    } else {
      rows.textContent = result ? 'Seleccioná al menos un trabajo para cotizar.' : 'Revisá los metros. Usá números positivos o cero, con un decimal como máximo.';
    }
    $('#total-title').textContent = travel === null ? 'Mano de obra' : 'Total estimado';
    $('#total').textContent = result?.labor ? money(result.total) : '—';
    $('#installments').textContent = result?.labor ? '50 % al empezar y 50 % al terminar. Dos pagos de ' + money(result.advance) + ' en efectivo.' : '';
    const notice = quote.dataset.demo === '1' ? 'Valores de prueba. ' : '';
    const summary = travel === null ? 'Elegí tu zona para sumar el traslado. ' :
      (result?.labor ? 'Total con traslado incluido, ' + money(result.total) + '. ' : '');
    $('#estimate-info').textContent = summary + notice + 'Materiales aparte. Hasta 5 días hábiles de obra, sujeto a evaluación.';
    $('#quote [type=submit]').disabled = !result?.labor;
  }

  function submit(event) {
    event.preventDefault();
    const form = event.currentTarget;
    syncLocation(form);
    if (!form.reportValidity()) return;
    const {place, travel} = locationInfo(form);
    const estimate = form === quote ? offer() : null;
    if (travel === null || (form === quote && !estimate?.labor)) return;
    const text = message({name:form.elements.nombre.value.trim(), place,
      description:form.elements.detalle?.value.trim(), topic, estimate, demo:form.dataset.demo === '1'});
    track(estimate ? 'calculator' : placement);
    window.open('https://wa.me/' + document.body.dataset.phone + '?text=' + encodeURIComponent(text), '_blank', 'noopener,noreferrer');
  }

  for (const form of [direct,quote].filter(Boolean)) {
    const refresh = () => {
      syncLocation(form);
      if (form === quote) renderQuote();
    };
    form.addEventListener('input', event => {
      if (form === quote) quoteEdited = true;
      if (event.target.name === 'zona') {
        form.elements.partido.value = '';
        form.elements.localidad.value = '';
      }
      refresh();
    });
    form.addEventListener('change', refresh);
    form.addEventListener('submit', submit);
    window.addEventListener('pageshow', refresh);
    refresh();
  }
  if (quote) {
    quote.hidden = false;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => {
        document.body.classList.toggle('quoting',entries[0].isIntersecting);
      }, {rootMargin:'-90px 0px -30px'}).observe(quote);
    }
    $$('.stepper button').forEach(button => button.addEventListener('click', () => {
      const input = $('input',button.parentElement);
      input.value = Math.max(0,Math.round(((input.valueAsNumber || 0) + Number(button.dataset.delta))*10)/10);
      quoteEdited = true;
      renderQuote();
    }));
  }

  if (typeof modal.showModal === 'function') {
    links.forEach(link => link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      placement = link.dataset.placement;
      if (placement === 'floating' && quoteEdited && offer()?.labor) {
        $('#customer').scrollIntoView({block:'center'});
        const missing = $(':invalid', $('#customer'));
        (missing || $('#quote [type=submit]')).focus({preventScroll:true});
        return;
      }
      topic = link.dataset.topic;
      $('#tema').textContent = topic ? 'Tu consulta sobre «' + topic + '»' : 'Dejanos la zona del trabajo y prepará tu mensaje.';
      modal.showModal();
      direct.elements.zona.focus();
    }));
    $('.inline-link',modal).addEventListener('click',() => modal.close());
  }

  $$('dialog').forEach(dialog => {
    $('.close',dialog).addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (event.clientX<r.left || event.clientX>r.right || event.clientY<r.top || event.clientY>r.bottom) dialog.close();
    });
  });

  const lightbox = $('.lightbox');
  if (typeof lightbox.showModal === 'function') {
    $$('.gallery-link').forEach(link => link.addEventListener('click', event => {
      event.preventDefault();
      const img = $('img',lightbox);
      img.src = link.href;
      img.alt = $('img',link).alt;
      $('figcaption',lightbox).textContent = link.dataset.caption;
      lightbox.showModal();
    }));
  }

  const normalize = text => text.toLocaleLowerCase('es').normalize('NFD').replace(/[\u0300-\u036f]/g,'')
    .replace(/\bposos?\b|\bpozos\b/g,'pozo').replace(/\bnegros?\b|\bciegos\b/g,'ciego')
    .replace(/[^a-z0-9]+/g,' ').trim();
  const search = $('#guide-search');
  if (search) {
    let category = 'Todas';
    const items = $$('.filter-item').map(el => ({el,terms:normalize(el.dataset.search)}));
    const filters = $$('.filter-button');
    const update = () => {
      const words = normalize(search.value).split(' ').filter(w => w && !/^(el|la|los|las|un|una|es|y|a|al|de|del|en|que|como|mi|me|se|por|para|puedo|hacer|con|le|lo|tengo|muy|ya)$/.test(w));
      let count = 0;
      items.forEach(({el,terms}) => {
        el.hidden = !((category==='Todas' || el.dataset.category===category) && words.every(word => terms.includes(word)));
        if (!el.hidden) count++;
      });
      $('.result-count').textContent = count + (count===1 ? ' artículo' : ' artículos');
      $('.empty-results').hidden = count>0;
    };
    search.addEventListener('input',update);
    filters.forEach(button => button.addEventListener('click', () => {
      category = button.dataset.category;
      filters.forEach(b => b.setAttribute('aria-pressed',String(b===button)));
      update();
    }));
    update();
  }

  document.addEventListener('click', e => {
    if (menu.open && (!menu.contains(e.target) || e.target.closest('a'))) menu.open=false;
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && menu.open) {menu.open=false;$('summary',menu).focus();}
  });
  const hero = $('#inicio');
  if (hero) {
    const slides = $$('.swiper-slide',hero);
    const dots = $$('.slide-nav button[data-index]',hero);
    const rotation = $('.rotation',hero);
    let index=0, startX, startY, timer, playing = !reduced.matches;
    function play(enabled) {
      playing = enabled;
      clearInterval(timer);
      rotation.classList.toggle('paused', !playing);
      rotation.setAttribute('aria-label', playing ? 'Pausar carrusel' : 'Reproducir carrusel');
      if (playing) timer = setInterval(() => {
        if (!document.hidden && !document.querySelector('dialog[open]') &&
            hero.getBoundingClientRect().bottom > 180 && !$('.current',hero).matches(':focus-within')) show(index+1);
      }, 9500);
    }
    rotation.addEventListener('click', () => play(!playing));
    hero.addEventListener('click', event => {
      if (!rotation.contains(event.target)) play(false);
    });
    hero.addEventListener('focusin',event => {if (!rotation.contains(event.target)) play(false)});
    reduced.addEventListener('change', () => play(!reduced.matches));
    play(playing);
    function show(next) {
      index = (next+slides.length)%slides.length;
      slides.forEach((slide,i) => {
        slide.classList.toggle('current',i===index);
        slide.inert = i!==index;
        dots[i].setAttribute('aria-pressed',String(i===index));
      });
    }
    $('.prev',hero).addEventListener('click',()=>show(index-1));
    $('.next',hero).addEventListener('click',()=>show(index+1));
    dots.forEach((button,i)=>button.addEventListener('click',()=>show(i)));
    hero.addEventListener('touchstart',e=>{startX=e.touches[0].clientX;startY=e.touches[0].clientY;},{passive:true});
    hero.addEventListener('touchend',e=>{
      const x=e.changedTouches[0].clientX-startX, y=e.changedTouches[0].clientY-startY;
      if (Math.abs(x)>50 && Math.abs(x)>1.5*Math.abs(y)) {play(false);show(index+(x<0 ? 1 : -1));}
    },{passive:true});
    hero.addEventListener('keydown',e=>{
      if (['ArrowLeft','ArrowRight'].includes(e.key)) {
        show(index+(e.key==='ArrowLeft' ? -1 : 1));
        dots[index].focus({preventScroll:true});
      }
    });
  }

  if (!reduced.matches && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      for (const entry of entries) if (entry.isIntersecting) {
        entry.target.classList.add('arrive');
        observer.unobserve(entry.target);
      }
    }, {threshold:0.04});
    $$('.section-head, .process-grid article, .service-card, .gallery-grid figure, .contact-section, .about, .faq details, .quote-items, .receipt').forEach(el => observer.observe(el));
  }
})();
