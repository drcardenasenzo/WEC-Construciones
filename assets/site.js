'use strict';

// Mano de obra en pesos. La planilla de AAPSyA publica un pozo de referencia
// por volumen, no una tarifa por metro de profundidad. Ver informacion/#precios.
function wellReference(depth, diameter, {base, volumen, diametro}) {
  if (depth === 0) return {price:0};
  if (!Number.isFinite(depth) || !Number.isSafeInteger(base) || base<=0 || !(volumen>0) || !Number.isFinite(volumen)) return null;
  const width = diameter ?? diametro;
  const volume = Math.PI * (width / 2) ** 2 * depth;
  // Alcance que modela la web. Estos límites no son criterios constructivos.
  if (!Number.isFinite(width) || !Number.isFinite(volume) || width < 1 || width > 1.5 || depth < 3 || depth > 6 || volume > 10) return null;
  const price = Math.round(base * Math.max(1, volume / volumen) / 1000) * 1000;
  const label = 'Pozo de ' + number(depth) + ' m, Ø ' + number(width) + ' m' + (diameter == null ? ' estimado' : '');
  return {price, volume, label, floor: volume <= volumen};
}

function calculate({well, chamber, pipes, travel}) {
  if (!well || !chamber || !Array.isArray(pipes)) return null;
  const valid = n=>Number.isSafeInteger(n) && n >= 0;
  if (![well.price,chamber.price,...pipes.map(p=>p.price)].every(valid) || (travel !== null && !valid(travel))) return null;
  const lines = [];
  if (well.price) lines.push([well.label,well.price]);
  if (chamber.price) lines.push([chamber.label,chamber.price]);
  let lengthCm = 0;
  for (const {meters, label, price} of pipes) {
    if (!Number.isFinite(meters) || meters < 0) return null;
    const cm = Math.round(meters * 100);
    lengthCm += cm;
    if (Math.abs(meters * 100 - cm) > 1e-7 || lengthCm > 10000) return null;
    if (cm) lines.push([number(meters) + ' m ' + label, Math.round(cm * price / 100)]);
  }
  const labor = lines.reduce((sum, [,price]) => sum + price, 0);
  if (!valid(labor) || !valid(labor + (travel || 0))) return null;
  if (labor && travel !== null) lines.push(['Traslado estimado',travel]);
  const total = labor ? labor + (travel || 0) : 0;
  return {lines, total, labor, travel, advance: total / 2, includesWell:Boolean(well.price)};
}

function meters(raw, blankAllowed=false) {
  const text=raw.trim().replace(',','.');
  if (!text && blankAllowed) return 0;
  return /^(?:\d{1,5}(?:\.\d{1,2})?|\.\d{1,2})$/.test(text) ? Number(text) : NaN;
}

function number(value) {
  return value.toLocaleString('es-AR',{maximumFractionDigits:2});
}

function money(value) {
  return '$' + (Number.isInteger(value) ? number(value) : value.toLocaleString('es-AR',{minimumFractionDigits:2,maximumFractionDigits:2}));
}

function message({name, place, description, topic, estimate, date, coverage, water, guide}) {
  const parts = ['Hola, me contacto desde la página web de WEC Construcciones.' + (name ? ' Soy ' + name + '.' : ''), 'La obra es en ' + place + '.'];
  if (water) parts.push('La obra es en una isla o requiere traslado por agua.');
  if (coverage) parts.push('Quisiera confirmar si llegan a mi localidad.');
  if (estimate) {
    const subtotal = estimate.travel === null;
    parts.push('', 'Mi presupuesto provisorio es de ' + money(estimate.total) + ' de referencia en efectivo' + (subtotal ? ', sin traslado' : '') + '.',
      ...estimate.lines.map(([label, price]) => '• ' + label + ' — ' + (price ? money(price) : 'sin adicional estimado')),
      'Materiales y equipos aparte. 50 % al iniciar y 50 % al finalizar' + (subtotal ? '.' : ' (' + money(estimate.advance) + ' cada pago estimado).'));
    if (estimate.network) parts.push('Quisiera confirmar la conexión a la red cloacal y la viabilidad de la obra en CABA.');
    else if (estimate.includesWell) parts.push('Para un pozo habitual, hasta 5 días hábiles estimados según la evaluación.');
    parts.push('Referencia del ' + date + '. Sujeta a revisión del lugar y factibilidad.');
  } else if (topic) {
    parts.push('Consulto por «' + topic + '».');
  }
  if (guide && (estimate || !topic?.includes(guide))) parts.push('Llegué desde la guía «' + guide + '».');
  if (description) parts.push(description);
  parts.push('', 'Me gustaría conversar sobre mi caso, obtener más información y pedirles un presupuesto definitivo.');
  return parts.join('\n');
}

if (typeof module !== 'undefined') module.exports = {calculate, message, meters, wellReference};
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
    const {zona, partido, localidad, isla} = form.elements;
    const provincial = zona.value === 'Provincia de Buenos Aires';
    $('.district',form).hidden = partido.disabled = !provincial;
    $('.person',form).hidden = localidad.disabled = !zona.value;
    $('.town-title',form).textContent = provincial ? (partido.value==='Otro partido' ? 'Localidad y partido' : 'Localidad') : 'Barrio';
    localidad.placeholder = provincial ? 'Ej. Paso del Rey' : 'Ej. Villa Devoto';
    const river = provincial && partido.selectedOptions[0]?.hasAttribute('data-islands');
    $('.river-access',form).hidden = isla.disabled = !river;
    if (!river) isla.checked=false;
  }

  function locationInfo(form) {
    const {zona, partido, localidad, isla} = form.elements;
    const select = partido.disabled ? zona : partido;
    const fee = select.selectedOptions[0]?.dataset.fee;
    const place = [localidad.value.trim(), partido.disabled || partido.value==='Otro partido' ? '' : partido.value, zona.value]
      .filter((value, index, all) => value && all.indexOf(value) === index).join(', ');
    const water = !isla.disabled && (isla.checked || /(?:^|\s)(?:delta|islas?)(?:\s|$)/i.test(localidad.value));
    const coverage = water || (!partido.disabled && Boolean(partido.value) && partido.selectedOptions[0].hasAttribute('data-check-area'));
    return {place, water, coverage, travel: coverage || fee == null ? null : Number(fee)};
  }

  const wellData = quote && JSON.parse(quote.dataset.wells);
  let calculated = false;
  const chamberInfo = {
    '0':'Si ya tenés una cámara que se puede conservar, dejá esta opción.',
    septica:'Cámara rectangular construida en el lugar. La capacidad y las medidas se definen para tu vivienda. Para instalar una prefabricada, consultanos.',
    biodigestor:'Contempla la instalación con base, muros de contención y cámara de lodos. Equipo y disposición del efluente aparte. Confirmamos el alcance según el modelo.',
    cemento:'Instalación de una cámara de acceso a la cañería para su revisión. No cumple la función de una cámara séptica.',
    plastica:'Colocación de una cámara de inspección plástica sobre mortero. Sirve para revisar las cañerías.'
  };
  function syncItems() {
    const {sinPozo,profundidad,diametro,camara}=quote.elements;
    $('#well-measures').hidden=profundidad.disabled=diametro.disabled=sinPozo.checked;
    $('#chamber-info').textContent=chamberInfo[camara.value];
  }
  function quantities() {
    const elements = quote.elements;
    const depth = elements.sinPozo.checked ? 0 : meters(elements.profundidad.value);
    const diameter = !depth || !elements.diametro.value.trim() ? null : meters(elements.diametro.value);
    const pipes = $$('.pipe input',quote).map(input => ({
      meters: meters(input.value,true), price: Number(input.dataset.price), input,
      label: input.name === 'tierra' ? 'sobre tierra' : 'bajo piso o cemento'
    }));
    const camera = elements.camara.selectedOptions[0];
    const captions={plastica:'Cámara de inspección plástica',cemento:'Cámara de inspección de cemento',septica:'Cámara séptica rectangular en obra',biodigestor:'Instalación de biodigestor'};
    const chamber = {price:Number(camera.dataset.price),label:captions[camera.value] || camera.textContent};
    return {depth,diameter,pipes,chamber};
  }

  function offer() {
    const {depth,diameter,pipes,chamber} = quantities();
    const well = wellReference(depth,diameter,wellData);
    if (!well || (!depth && !quote.elements.sinPozo.checked)) return null;
    const estimate=calculate({well,chamber,pipes,travel:locationInfo(quote).travel});
    if (estimate) estimate.network=quote.elements.zona.value==='Capital Federal' &&
      (well.price>0 || ['biodigestor','septica'].includes(quote.elements.camara.value));
    return estimate;
  }

  function clearError() {
    const previous=$('.quote-items [aria-invalid=true]');
    if (previous) {
      previous.removeAttribute('aria-invalid');
      previous.removeAttribute('aria-errormessage');
    }
    $('#quote-error').hidden=true;
  }

  function state(step) {
    calculated = step === 'ready';
    $('#quote-output').hidden = !calculated;
    $('#quote-intro').hidden = step !== 'editing';
    $('#custom-result').hidden = step !== 'custom';
    clearError();
    $('.edit-measures',quote).hidden=step==='editing';
    $('.clear-measures',quote).hidden=!$$('.quote-items input[type=text]').some(el=>el.value);
    $('#quote button[type=submit]').disabled = !calculated;
    $$('#customer input, #customer select, #customer textarea').forEach(field => field.disabled = !calculated);
    if (calculated) syncLocation(quote);
    else {
      $('#total').textContent = '';
      $('#lines').replaceChildren();
      for(const id of ['installments','estimate-info','scope']) $('#'+id).textContent = '';
    }
  }

  function renderQuote() {
    const result = offer();
    if (!result?.labor) return state('editing');
    const {travel,coverage,water} = locationInfo(quote);
    const {depth,diameter}=quantities();
    const well=wellReference(depth,diameter,wellData);
    const rows = $('#lines');
    rows.replaceChildren();
    for (const [label,price] of result.lines) {
      const row = document.createElement('div');
      const name = document.createElement('span');
      const amount = document.createElement('strong');
      name.textContent = label;
      amount.textContent = price ? money(price) : 'Sin adicional';
      row.append(name,amount);
      rows.append(row);
    }
    $('#total-title').textContent = travel === null ? 'Mano de obra desde' : 'Estimación desde';
    $('#total').textContent = money(result.total);
    $('#installments').textContent = travel===null ? 'Importe sin traslado. 50 % al iniciar y 50 % al terminar.' :
      'En efectivo, dos pagos estimados de ' + money(result.advance) + '. Uno al iniciar y otro al terminar.';
    const scope=[];
    if (well.price) {
      scope.push('Volumen estimado de ' + number(well.volume) + ' m³. ' +
         (well.floor ? 'Se toma como mínimo el valor de referencia de ' : 'Se proyecta el valor por volumen a partir de ') + number(wellData.volumen) + ' m³.');
    }
    if (quote.elements.camara.value==='biodigestor') scope.push('La salida del efluente requiere evaluación aparte.');
    if (meters(quote.elements.cemento.value,true)>0) scope.push('Incluye picado simple, sin reposición de piso.');
    $('#scope').textContent = scope.join(' ');
    const summary = water ? 'Para las islas primero confirmamos la cobertura y el acceso. Este valor no incluye traslado.' :
      coverage ? 'Cobertura y traslado a confirmar. Podés enviarnos estas medidas.' :
      travel === null ? 'Elegí tu zona para sumar el traslado.' : 'Con traslado estimado según la zona, desde ' + money(result.total) + '.';
    const network = result.network;
    $('#estimate-info').textContent = summary + ' Materiales y equipos aparte. ' +
      (network ? 'En CABA verificamos primero la conexión a la red cloacal y la viabilidad de la obra.' :
       well.price ? 'Hasta 5 días hábiles para un pozo habitual, sujeto a evaluación.' : 'Precio y plazo sujetos a evaluación.');
  }

  function generate() {
    const {depth,diameter,pipes,chamber} = quantities();
    const error = (input, text) => {
      state('editing');
      const alert=$('#quote-error');
      input.setAttribute('aria-invalid','true');
      input.setAttribute('aria-errormessage',alert.id);
      input.closest('.pipe,.well-fields,.work-picker').after(alert);
      alert.hidden=false;
      alert.textContent=text;
      input.focus({preventScroll:true});
      input.scrollIntoView({block:'center'});
    };
    if (!quote.elements.sinPozo.checked && !(depth>0)) {
      return error($('#depth'),'Ingresá la profundidad de tu proyecto en metros o marcá que no necesitás pozo nuevo.');
    }
    if (diameter!==null && !(diameter>0)) return error(quote.elements.diametro,'Revisá el diámetro o dejalo vacío para usar la medida de referencia.');
    const invalid = pipes.find(p => !Number.isFinite(p.meters));
    if (invalid) return error(invalid.input,'Ingresá metros con hasta dos decimales, por ejemplo 2,55. Si no hay caños nuevos, dejalo vacío.');
    if (!depth && !pipes.some(p=>p.meters) && !chamber.price) {
      return error(quote.elements.camara,'Elegí una cámara, un biodigestor o los metros de conexión que necesitás.');
    }
    if (!offer()) {
      const detail = depth ? ['pozo de ' + number(depth) + ' m' + (diameter ? ', Ø ' + number(diameter) + ' m' : '')] : [];
      if (chamber.price) detail.push(chamber.label);
      for (const p of pipes) if (p.meters) detail.push(number(p.meters) + ' m ' + p.label);
      $('#custom-result p').textContent = 'Para estimar esta obra (' + detail.join(', ') + ') necesitamos revisar el proyecto. Podés enviar estas medidas por WhatsApp.';
      const link=$('#custom-result a');
      link.dataset.topic = detail.join(', ');
      const fallback=new URL(link.href);
      fallback.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Quería consultar por '+link.dataset.topic+'.');
      link.href=fallback.href;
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
    const {place,travel,coverage,water} = locationInfo(form);
    const estimate = form === quote ? offer() : null;
    if (form === quote) {
      if (!estimate?.labor) {generate();return;}
      if (travel === null && !coverage) return;
      // Volver a mostrar el importe antes de enviar si el navegador autocompletó datos.
      if ($('#total').textContent!==money(estimate.total)) {renderQuote();return;}
    }
    const text = message({name:form.elements.nombre.value.trim(),place,
      description:form.elements.detalle?.value.trim(), topic:estimate?'':topic,estimate,date:form.dataset.date,coverage,water,
      guide:context.guide});
    track(estimate ? 'calculator' : placement);
    window.open('https://wa.me/' + document.body.dataset.phone + '?text=' + encodeURIComponent(text), '_blank', 'noopener,noreferrer');
  }

  // En la portada, el formulario de contacto y el presupuesto comparten la zona.
  // Los comentarios y el nombre se conservan únicamente en su propio formulario.
  function copyArea(from, to) {
    for (const name of ['zona','partido','localidad']) {
      const field=to.elements[name], value=from.elements[name].value;
      field.value=value;
      if (field.value!==value) field.value='';
    }
    to.elements.isla.checked=from.elements.isla.checked;
    if (to===direct || calculated) syncLocation(to);
  }
  for (const form of [direct,quote].filter(Boolean)) {
    const refresh = event => {
      if (form === quote && event.target.closest('.quote-items')) {
        syncItems();
        state('editing');
        return;
      }
      if (event.target.name==='zona' && event.type==='input') {
        form.elements.partido.value = '';
        form.elements.localidad.value = '';
      }
      if (event.target.name==='partido' && event.type==='input') {
        form.elements.localidad.value='';
        form.elements.isla.checked=false;
      }
      syncLocation(form);
      if (quote && ['zona','partido','isla','localidad'].includes(event.target.name)) {
        copyArea(form,form===quote?direct:quote);
        if (calculated && (event.target.name!=='localidad' || !quote.elements.isla.disabled)) renderQuote();
      }
    };
    form.addEventListener('input',refresh);
    form.addEventListener('change',refresh);
    form.addEventListener('submit',submit);
  }
  // Al cambiar de página solo pasan nombres del listado y el título público de la guía.
  // Se consumen una sola vez, en la pestaña y el destino elegidos por el visitante.
  const context={};
  const handoff='wec-consulta';
  const areaPage=$('.local-page[data-district]');
  const areaPicker=$('.town-picker input');
  const article=$('.article-header h1');
  const contextLine=$('.trade-page .local-hero .eyebrow,.service-intro .eyebrow,.basin-top .eyebrow');
  const initialLine=contextLine?.cloneNode(true);
  const estimateHead=$('#presupuesto .section-head,#medidas .section-head');
  function showArea() {
    const place=[context.town,context.district].filter((v,i,a)=>v && a.indexOf(v)===i).join(' · ');
    if (contextLine) {
      contextLine.replaceChildren(...initialLine.cloneNode(true).childNodes);
      if (place) contextLine.lastChild.textContent=place;
    }
    if (estimateHead) {
      $('.chosen-location',estimateHead)?.remove();
      if (place) {
        const note=document.createElement('p');
        note.className='chosen-location note';
        note.textContent='Obra en '+place+'. Podés cambiar la zona al consultar.';
        estimateHead.append(note);
      }
    }
  }
  function receiveContext() {
    let data;
    try {
      const raw=sessionStorage.getItem(handoff);
      if (!raw) return;
      sessionStorage.removeItem(handoff);
      data=JSON.parse(raw);
    } catch {return;}
    if (data?.target!==location.pathname+location.hash || !(data.until>Date.now())) return;
    if (typeof data.guide==='string') context.guide=data.guide.slice(0,180);
    const capital=data.district==='Capital Federal';
    if (!capital && (!data.district || ![...direct.elements.partido.options].some(o=>o.value===data.district))) return;
    context.district=data.district;
    context.town=typeof data.town==='string'?data.town.slice(0,70):'';
    for (const form of [direct,quote].filter(Boolean)) {
      const {zona,partido,localidad,isla}=form.elements;
      zona.value=capital?data.district:'Provincia de Buenos Aires';
      partido.value=capital?'':data.district;
      localidad.value=context.town;
      isla.checked=false;
    }
    showArea();
  }
  document.addEventListener('click',event=>{
    if (event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const anchor=event.target.closest('a[href]');
    if (!anchor || anchor.target==='_blank') return;
    const url=new URL(anchor.getAttribute('href'),document.baseURI);
    if (url.origin!==location.origin || url.pathname===location.pathname) return;
    if (!/\/servicios\/[a-z0-9-]+\/$|\/piscinas\/calculadora\/$/.test(url.pathname) &&
        !/^#(?:presupuesto|calcular-(?:camara|biodigestor|inspeccion|tendido|pozo-y-camara)|medidas|medir-(?:revoque|ceramico|porcelanato|patio))$/.test(url.hash)) return;
    const district=anchor.dataset.district || areaPage?.dataset.district || context.district;
    const guide=article?.textContent.trim() || context.guide;
    if (!district && !guide) return;
    const town=areaPicker ? [...areaPicker.list.options].find(o=>o.value===areaPicker.value.trim())?.value :
      anchor.dataset.town || context.town;
    try {
      sessionStorage.setItem(handoff,JSON.stringify({target:url.pathname+url.hash,until:Date.now()+300000,district,town,guide}));
    } catch { /* La navegación también funciona si se bloquea el almacenamiento. */ }
  });
  document.addEventListener('input',event=>{
    if (!context.district || !['zona','partido','localidad'].includes(event.target.name)) return;
    if (event.target.name!=='localidad') delete context.district;
    delete context.town;
    showArea();
  });
  window.addEventListener('pageshow', () => {
    receiveContext();
    syncLocation(direct);
    if (quote) {
      syncItems();
      if (calculated) {syncLocation(quote);renderQuote();}
    }
  });
  if (quote) {
    function preset() {
      const choice={'#calcular-biodigestor':'biodigestor','#calcular-camara':'septica',
        '#calcular-inspeccion':'cemento','#calcular-tendido':'0','#calcular-pozo-y-camara':'septica'}[location.hash];
      if (!choice) return;
      quote.elements.camara.value=choice;
      quote.elements.sinPozo.checked=location.hash!=='#calcular-pozo-y-camara';
      syncItems();
      state('editing');
    }
    window.addEventListener('hashchange',preset);
    preset();
    syncItems();
    state('editing');
    quote.hidden=false;
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => {
        document.body.classList.toggle('quoting',entries[0].isIntersecting);
      },{rootMargin:'-90px 0px -30px'}).observe(quote);
    }
    $('#compute').addEventListener('click',generate);
    const returnToWork=()=>{
      const input=quote.elements.sinPozo.checked ? quote.elements.camara : $('#depth');
      input.focus({preventScroll:true});
      $('.quote-items').scrollIntoView({block:'start'});
    };
    $('.edit-measures',quote).addEventListener('click',returnToWork);
    $('.clear-measures',quote).addEventListener('click',()=>{
      for (const input of $$('.quote-items input[type=text]')) input.value='';
      state('editing');
      returnToWork();
    });
    $('.quote-items').addEventListener('keydown',event=>{
      if (event.key==='Enter' && event.target.tagName==='INPUT') {event.preventDefault();generate();}
    });
    $$('.stepper button').forEach(button => button.addEventListener('click', () => {
      const input = $('input',button.parentElement);
      const current = meters(input.value,true);
      if (!Number.isFinite(current)) { generate(); return; }
      const next = current + Number(button.dataset.delta);
      if(next>99999.99) return;
      input.value = Math.max(0, Math.round(next*100)/100).toString().replace('.',',');
      state('editing');
    }));
  }

  if (typeof modal.showModal === 'function') {
    // El diálogo respeta el alcance y la opción del cotizador ofrecida en la página.
    const alternate=$('.inline-link',modal);
    const summary=$('.article-checklist,.service-intro');
    if (alternate && summary) {
      const budget=$('.actions a[href*="#calcular-"],.actions a[href$="#presupuesto"]',summary);
      alternate.hidden=!budget;
      if (budget) {
        alternate.href=budget.href;
        alternate.textContent=budget.textContent.trim();
      }
    }
    links.forEach(link => link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      placement = link.dataset.placement;
      if ((placement==='floating' || placement==='contact') && calculated && offer()?.labor) {
        const target = $(':invalid', $('#customer')) || $('#quote [type=submit]');
        target.focus({preventScroll:true});
        target.scrollIntoView({block:'center'});
        return;
      }
      const custom=(placement==='floating' || placement==='contact') && quote && !$('#custom-result').hidden;
      topic = (custom ? $('#custom-result a') : link).dataset.topic;
      const summary=link.dataset.summary;
      const subject=$('#tema');
      subject.textContent = summary || (topic ? 'Tu consulta sobre «' + topic + '»' : 'Dejanos la zona del trabajo y prepará tu mensaje.');
      $('#message-detail')?.remove();
      if (summary && topic.startsWith(summary)) {
        const details=document.createElement('details');
        details.id='message-detail';
        const label=document.createElement('summary');
        label.textContent='Ver detalle del cálculo';
        const amount=document.createElement('p');
        amount.textContent=topic.slice(summary.length).replace(/^[. ·]+/,'')+'.';
        details.append(label,amount);
        subject.after(details);
      }
      modal.showModal();
      modal.scrollTop=0;
      const firstEmpty=$(':required:invalid',direct);
      (firstEmpty || direct.elements.detalle || direct.elements.zona).focus({preventScroll:true});
    }));
    alternate?.addEventListener('click',() => modal.close());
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
      aliases:(el.dataset.aliases || '').split('|').map(normalize).filter(Boolean),
      title:normalize($('h2,h3', el).textContent)
    }));
    const filters = $$('.filter-button');
    const update = () => {
      const phrase = normalize(search.value);
      const words = phrase.split(' ').filter(w => w && !/^(el|la|los|las|un|una|es|y|a|al|de|del|en|que|como|mi|me|se|por|para|puedo|hacer|con|le|lo|tengo|muy|ya)$/.test(w));
      let count = 0;
      // Ordenar primero la consulta principal, luego las coincidencias del título.
      for (const item of items) {
        const {el,terms,query,title,aliases} = item;
        const alias=aliases.some(a=>a===phrase);
        el.hidden = !((category==='Todas' || el.dataset.category===category) &&
          (alias || words.every(word => terms.includes(word) || aliases.some(a=>a.includes(word)))));
        item.score = 0;
        if (el.hidden) continue;
        count++;
        if (words.length) {
          if (query === phrase) item.score += 50;
          if (alias) item.score += 40;
          else if (aliases.some(a=>a.includes(phrase))) item.score += 10;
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
  const controls = $$(`.slide-control.next, .swiper-slide .actions, .studio, .measure,
    .contact-section .actions, .summary .actions, .article-checklist .actions, .article-aside .button,
    .faq summary, .actions .primary, .filters, .article-image figcaption, .local-photo figcaption,
    .local-hero .actions, .local-brief > .wa-link, .other-local, .other-work, .local-brief input,
    .brief-controls fieldset, .local-reads, .local-end, .works-menu a, .works-extra .actions,
    .basin-notes nav, .region-map, .area-finder, .area-shortcuts, .map-source a, .work-sources,
    .local-office a, .area-neighbors nav, #quote, #pool-quote, .local-story .button, .area-coverage .button,
    .section-head, .page-intro h1, .local-hero h1, .service-intro h1, .local-intro,
    .reading .summary h1, .article-lead, .toc a, .work-choices, .custom-quote,
    .card-copy :is(h2,h3), .guide-card :is(h2,h3), .guide-card .inline-link, .footer nav`);
  if (bubble && controls.length) {
    let frame;
    let nearby=controls;
    function clearControls() {
      frame = null;
      const b = bubble.getBoundingClientRect();
      const overlap = nearby.some(el => {
        if (el.closest('[inert]')) return false;
        const r = el.getBoundingClientRect();
        return r.width && r.right > b.left - 4 && r.left < b.right + 4 && r.bottom > b.top - 4 && r.top < b.bottom + 4;
      });
      bubble.classList.toggle('controls-clear',overlap);
    }
    function refresh() {
      if (!frame) frame = requestAnimationFrame(clearControls);
    }
    // En listados largos, revisar solo los controles cercanos al área visible.
    if ('IntersectionObserver' in window && controls.length>24) {
      const visible=new Set();
      const proximity=new IntersectionObserver(entries=>{
        for (const item of entries) {
          if (item.isIntersecting) visible.add(item.target);
          else visible.delete(item.target);
        }
        nearby=[...visible];
        refresh();
      },{rootMargin:'160px 0px'});
      controls.forEach(control=>proximity.observe(control));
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
