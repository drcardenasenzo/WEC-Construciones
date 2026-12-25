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

function meters(raw,blankAllowed=false) {
  const text=raw.trim().replace(',','.');
  if (!text && blankAllowed) return 0;
  return /^(?:\d{1,6}(?:\.\d)?|\.\d)$/.test(text) ? Number(text) : NaN;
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

if (typeof module !== 'undefined') module.exports = {calculate, message, meters};
if (typeof document !== 'undefined') (() => {
  const $ = (selector, root=document) => root.querySelector(selector);
  const $$ = (selector, root=document) => [...root.querySelectorAll(selector)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const quote = $('#quote');
  const modal = $('#consulta');
  const direct = $('#consulta-form');
  const menu = $('.mobile-nav');
  const links = $$('.wa-link');
  let topic = '', placement = 'form';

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

  const depths = quote && JSON.parse(quote.dataset.wells);
  let calculated = false;
  function quantities() {
    const elements = quote.elements;
    const depth = elements.sinPozo.checked ? 0 : meters(elements.profundidad.value);
    const pipes = $$('.pipe input',quote).map(input => ({
      meters: meters(input.value,true), price: Number(input.dataset.price), input,
      label: input.name === 'tierra' ? 'sobre tierra' : 'sobre cemento u otro piso'
    }));
    const camera = $('input[name=camara]:checked', quote);
    const chamber = {price:Number(camera.dataset.price),label:camera.nextElementSibling.textContent};
    return {depth,pipes,chamber};
  }

  function offer() {
    const {depth,pipes,chamber} = quantities();
    if (depth && !Object.hasOwn(depths,depth)) return null;
    const well = {price:depths[depth] || 0,label:depth+' metros'};
    return calculate({well,chamber,pipes,travel:locationInfo(quote).travel});
  }

  function state(step) {
    calculated = step === 'ready';
    $('#quote-output').hidden = !calculated;
    $('#quote-intro').hidden = step !== 'editing';
    $('#custom-result').hidden = step !== 'custom';
    $('#quote-error').hidden = true;
    $('#quote button[type=submit]').disabled = !calculated;
    $$('#customer input, #customer select, #customer textarea').forEach(field => field.disabled = !calculated);
    if (calculated) syncLocation(quote);
    else {
      $('#total').textContent = '';
      $('#lines').replaceChildren();
      $('#installments').textContent = '';
      $('#estimate-info').textContent = '';
    }
  }

  function renderQuote() {
    const result = offer();
    if (!result?.labor) return state('editing');
    const {travel} = locationInfo(quote);
    const rows = $('#lines');
    rows.replaceChildren();
    for (const [label,price] of result.lines) {
      const row = document.createElement('div');
      const name = document.createElement('span');
      const amount = document.createElement('strong');
      name.textContent = label;
      amount.textContent = price ? money(price) : 'Sin cargo';
      row.append(name,amount);
      rows.append(row);
    }
    $('#total-title').textContent = travel === null ? 'Mano de obra' : 'Total estimado';
    $('#total').textContent = money(result.total);
    $('#installments').textContent = '50 % al empezar y 50 % al terminar. Dos pagos de ' + money(result.advance) + ' en efectivo.';
    const notice = quote.dataset.demo === '1' ? 'Valores de prueba. ' : '';
    const summary = travel === null ? 'Elegí tu zona para sumar el traslado. ' : 'Total con traslado incluido, ' + money(result.total) + '. ';
    $('#estimate-info').textContent = summary + notice + 'Materiales aparte. Hasta 5 días hábiles de obra, sujeto a evaluación.';
  }

  function generate() {
    const {depth,pipes,chamber} = quantities();
    const error = (input, text) => {
      state('editing');
      $('#quote-error').hidden=false;
      $('#quote-error').textContent=text;
      input.focus();
    };
    if (!quote.elements.sinPozo.checked && !(depth>0)) {
      return error($('#depth'),'Ingresá la profundidad de tu proyecto en metros o marcá que solo necesitás cámara o conexiones.');
    }
    const invalid = pipes.find(p => !Number.isFinite(p.meters));
    if (invalid) return error(invalid.input,'Usá una longitud positiva o cero. Podés ingresar un decimal con coma o punto.');
    if (!depth && !pipes.some(p=>p.meters) && !chamber.price) {
      return error($('input[name=camara]:checked',quote),'Indicá una cámara o los metros de conexión que necesitás.');
    }
    if (depth && !Object.hasOwn(depths,depth)) {
      const detail = ['pozo de ' + depth.toLocaleString('es-AR') + ' m'];
      if (chamber.price) detail.push('cámara de ' + chamber.label);
      for (const p of pipes) if (p.meters) detail.push(p.meters.toLocaleString('es-AR') + ' m ' + p.label);
      $('#custom-result p').textContent = 'Para un ' + detail.join(', ') + ' necesitamos evaluar la obra antes de dar un importe. Podés enviar estas medidas por WhatsApp.';
      $('#custom-result a').dataset.topic = detail.join(', ');
      state('custom');
    } else {
      state('ready');
      renderQuote();
    }
    const target = $('.receipt');
    target.focus({preventScroll:true});
    target.scrollIntoView({block:'nearest'});
    if (target.getBoundingClientRect().top < 90 || innerWidth <= 960) target.scrollIntoView({block:'start'});
  }

  function submit(event) {
    event.preventDefault();
    const form = event.currentTarget;
    if (form === quote && !calculated) {generate();return;}
    syncLocation(form);
    if (!form.reportValidity()) return;
    const {place,travel} = locationInfo(form);
    const estimate = form === quote ? offer() : null;
    if (form === quote && (travel === null || !estimate?.labor)) return;
    const text = message({name:form.elements.nombre.value.trim(),place,
      description:form.elements.detalle?.value.trim(), topic,estimate,demo:form.dataset.demo==='1'});
    track(estimate ? 'calculator' : placement);
    window.open('https://wa.me/' + document.body.dataset.phone + '?text=' + encodeURIComponent(text), '_blank', 'noopener,noreferrer');
  }

  for (const form of [direct,quote].filter(Boolean)) {
    const refresh = event => {
      if (form === quote && event.target.closest('.quote-items')) {
        $('#depth').disabled = form.elements.sinPozo.checked;
        state('editing');
        return;
      }
      if (event.target.name==='zona' && event.type==='input') {
        form.elements.partido.value = '';
        form.elements.localidad.value = '';
      }
      if (event.target.name==='partido' && event.type==='input') form.elements.localidad.value='';
      syncLocation(form);
      if (form === quote && calculated && ['zona','partido'].includes(event.target.name)) renderQuote();
    };
    form.addEventListener('input',refresh);
    form.addEventListener('change',refresh);
    form.addEventListener('submit',submit);
  }
  window.addEventListener('pageshow', () => {
    syncLocation(direct);
    if (quote) {
      $('#depth').disabled=quote.elements.sinPozo.checked;
      if (calculated) {syncLocation(quote);renderQuote();}
    }
  });
  if (quote) {
    state('editing');
    quote.hidden=false;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => {
        document.body.classList.toggle('quoting',entries[0].isIntersecting);
      },{rootMargin:'-90px 0px -30px'}).observe(quote);
    }
    $('#compute').addEventListener('click',generate);
    $('.quote-items').addEventListener('keydown',event=>{
      if (event.key==='Enter' && event.target.tagName==='INPUT') {event.preventDefault();generate();}
    });
    $$('.stepper button').forEach(button => button.addEventListener('click', () => {
      const input = $('input',button.parentElement);
      const next = (meters(input.value,true)||0) + Number(button.dataset.delta);
      input.value = Math.max(0, Math.round(next*10)/10).toString().replace('.',',');
      state('editing');
    }));
  }

  if (typeof modal.showModal === 'function') {
    links.forEach(link => link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      placement = link.dataset.placement;
      if (placement === 'floating' && calculated && offer()?.labor) {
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
    $('.inline-link',modal)?.addEventListener('click',() => modal.close());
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
    .replace(/\bcamaras\b/g,'camara').replace(/\bsepticas\b/g,'septica').replace(/\bbiodigestores\b/g,'biodigestor')
    .replace(/\bpozociego\b/g,'pozo ciego').replace(/\bcamaraseptica\b/g,'camara septica')
    .replace(/[^a-z0-9]+/g,' ').trim();
  const search = $('#guide-search');
  if (search) {
    let category = 'Todas';
    const grid = $('.library-grid');
    const items = $$('.filter-item').map((el,index) => ({
      el, index, terms:normalize(el.dataset.search), query:normalize(el.dataset.query),
      title:normalize($('h3', el).textContent)
    }));
    const filters = $$('.filter-button');
    const update = () => {
      const phrase = normalize(search.value);
      const words = phrase.split(' ').filter(w => w && !/^(el|la|los|las|un|una|es|y|a|al|de|del|en|que|como|mi|me|se|por|para|puedo|hacer|con|le|lo|tengo|muy|ya)$/.test(w));
      let count = 0;
      // Ordenar primero la consulta principal, luego las coincidencias del título.
      for (const item of items) {
        const {el,terms,query,title} = item;
        el.hidden = !((category==='Todas' || el.dataset.category===category) && words.every(word => terms.includes(word)));
        item.score = 0;
        if (el.hidden) continue;
        count++;
        if (words.length) {
          if (query === phrase) item.score += 50;
          if (title.includes(phrase)) item.score += 12;
          if (terms.includes(phrase)) item.score += 5;
          for (const word of words) {
            if (query.includes(word)) item.score += 3;
            if (title.includes(word)) item.score += 2;
          }
        }
      }
      items.sort((a,b) => b.score - a.score || a.index - b.index);
      items.forEach(({el}, index) => {
        if (grid.children[index] !== el) grid.insertBefore(el, grid.children[index]);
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
  // En una pantalla angosta, dejar el índice disponible sin anteponerlo a la lectura.
  const toc = $('.reading .toc');
  if (toc) {
    const narrow = matchMedia('(max-width: 960px)');
    const syncToc = () => {toc.open = !narrow.matches};
    syncToc();
    narrow.addEventListener('change',syncToc);
  }
  const strip = $('.announcement-bar');
  const pauseStrip = $('.pause-strip');
  pauseStrip.addEventListener('click',()=>{
    const paused=strip.classList.toggle('stopped');
    pauseStrip.textContent=paused?'Reanudar':'Pausar';
    pauseStrip.setAttribute('aria-label', paused?'Reanudar avisos':'Pausar avisos');
  });

  // Dejar libres los botones y las muestras cuando pasan bajo el acceso a WhatsApp.
  const bubble = $('.floating');
  const controls = $$('.slide-control.next, .swiper-slide .actions, .studio, .measure, .contact-section .actions, .summary .actions, .article-checklist .actions, .article-aside .button, .faq summary, .actions .primary, .filters');
  if (bubble && controls.length) {
    let frame;
    function clearControls() {
      frame = null;
      const b = bubble.getBoundingClientRect();
      const overlap = controls.some(el => {
        if (el.closest('[inert]')) return false;
        const r = el.getBoundingClientRect();
        return r.width && r.right > b.left - 4 && r.left < b.right + 4 && r.bottom > b.top - 4 && r.top < b.bottom + 4;
      });
      bubble.classList.toggle('controls-clear',overlap);
    }
    function refresh() {
      if (!frame) frame = requestAnimationFrame(clearControls);
    }
    window.addEventListener('scroll',refresh,{passive:true});
    window.addEventListener('resize',refresh);
    window.addEventListener('pageshow',refresh);
    if ('ResizeObserver' in window) new ResizeObserver(refresh).observe(document.body);
    refresh();
  }

  const hero = $('#inicio');
  if (hero) {
    const slides = $$('.swiper-slide',hero);
    const dots = $$('.slide-nav button[data-index]',hero);
    const rotation = $('.rotation',hero);
    let index=0, startX, startY, timer, playing = !reduced.matches;
    function play(enabled) {
      playing = enabled;
      clearInterval(timer);
      rotation.textContent = playing ? 'Pausar fotos' : 'Reanudar fotos';
      rotation.setAttribute('aria-label', playing ? 'Pausar fotos del carrusel' : 'Reanudar fotos del carrusel');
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
