'use strict';

// Mano de obra en pesos. La planilla de AAPSyA publica un pozo de referencia
// por volumen, no una tarifa por metro de profundidad. Ver informacion/#precios.
function wellReference(depth, diameter, {base, volumen, diametro, paso=1000}) {
  if (depth === 0) return {price:0};
  if (!Number.isFinite(depth) || !Number.isSafeInteger(base) || base<=0 || !(volumen>0) || !Number.isFinite(volumen)) return null;
  const width = diameter ?? diametro;
  const volume = Math.PI * (width / 2) ** 2 * depth;
  // Alcance que modela la web. Estos límites no son criterios constructivos.
  if (!Number.isFinite(width) || !Number.isFinite(volume) || width < 1 || width > 1.5 || depth < 3 || depth > 6 || volume > 10) return null;
  // El mínimo es exacto. Solo la proyección adicional se redondea en pasos de la tarifa.
  if (!Number.isSafeInteger(paso) || paso<=0) return null;
  const extra = base * Math.max(0, volume / volumen - 1);
  const price = base + Math.round(extra / paso) * paso;
  const diameterText = 'Ø ' + number(width) + ' m' + (diameter == null ? ' estimado' : '');
  const label = 'Pozo de ' + number(depth) + ' m, ' + diameterText;
  const heading = 'Pozo ciego de ' + number(depth) + ' m · ' + diameterText;
  return {price, volume, label, heading, floor: volume <= volumen};
}

function calculate({well, chamber, pipes, travel}) {
  if (!well || !chamber || !Array.isArray(pipes)) return null;
  const valid = n=>Number.isSafeInteger(n) && n >= 0;
  if (![well.price,chamber.price,...pipes.map(p=>p.price)].every(valid) || (travel !== null && !valid(travel))) return null;
  const items = [];
  if (well.price) items.push({kind:'well',label:well.label || 'Pozo ciego',heading:well.heading,price:well.price});
  if (chamber.price) items.push({kind:'chamber',label:chamber.label || 'Cámara',type:chamber.type,price:chamber.price});
  let lengthCm = 0;
  for (const {meters, label='de cañería', surface, price} of pipes) {
    if (!Number.isFinite(meters) || meters < 0) return null;
    const cm = Math.round(meters * 100);
    lengthCm += cm;
    if (Math.abs(meters * 100 - cm) > 1e-7 || lengthCm > 10000) return null;
    if (cm) items.push({kind:'pipe',label:number(meters) + ' m ' + label,measure:number(meters),
      surface:surface || label,price:Math.round(cm * price / 100)});
  }
  const lines = items.map(item=>[item.label,item.price]);
  const labor = lines.reduce((sum, [,price]) => sum + price, 0);
  if (!valid(labor) || !valid(labor + (travel || 0))) return null;
  if (labor && travel !== null) lines.push(['Traslado estimado',travel]);
  const total = labor ? labor + (travel || 0) : 0;
  return {items, lines, total, labor, travel, advance: total / 2, includesWell:Boolean(well.price)};
}

function meters(raw, blankAllowed=false) {
  const text=raw.trim().replace(',','.');
  if (!text && blankAllowed) return 0;
  return /^(?:\d{1,5}(?:\.\d{1,2})?|\.\d{1,2})$/.test(text) ? Number(text) : NaN;
}

function number(value) {
  return value.toLocaleString('es-AR',{maximumFractionDigits:2});
}

const {money,message} = typeof module === 'undefined' ? wecTicket : require('./ticket.js');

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
  let inquiry = {}, placement = 'form';

  // La medición de WEC no lee las respuestas ni la URL del mensaje. El formulario
  // y el presupuesto pueden estar abiertos a la vez y llevan recorridos separados.
  const flows = new WeakMap();
  const uuid = /^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/;
  const guidePath = /^\/(?:piscinas\/|albanileria\/)?guias\/[a-z0-9-]+\/$/;
  const canonicalPath = () => new URL($('link[rel=canonical]').href).pathname;
  let visitorRecord;
  function visitorId(opening) {
    const key = 'wec-visitante';
    const now = Date.now();
    const lifetime = 90 * 86400000;
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (typeof saved?.id==='string' && uuid.test(saved.id) && Number.isSafeInteger(saved.until) &&
          saved.until > now && saved.until <= now + lifetime) return saved.id;
      if (saved) localStorage.removeItem(key);
    } catch { /* Si se bloquea el almacenamiento, el ID queda en esta página. */ }
    if (!visitorRecord || visitorRecord.until <= now) {
      visitorRecord = {id:crypto.randomUUID(), until:now + lifetime};
    }
    if (opening) {
      try {
        localStorage.setItem(key, JSON.stringify(visitorRecord));
        const id = visitorRecord.id;
        visitorRecord = null;
        return id;
      } catch {}
    }
    return visitorRecord.id;
  }
  function measure(kind, source, form) {
    try {
      if (!['https://www.wecconstrucciones.com.ar','https://wecconstrucciones.com.ar'].includes(location.origin)) return;
      const path = canonicalPath();
      if (path === '/404/' || !/^\/(?:[a-z0-9-]+\/)*$/.test(path)) return;
      if (typeof source!=='string' || !/^[a-z0-9_-]{1,48}$/.test(source)) source = 'form';
      const opening = kind === 'open';
      const visitor = visitorId(opening);
      const flow = (!opening && flows.get(form)) || crypto.randomUUID();
      if (opening) flows.set(form,flow);
      const via = context.via || '';
      const body = JSON.stringify({id:crypto.randomUUID(),visitor,flow,kind,path,source,via});
      fetch('https://panel.wecconstrucciones.com.ar/evento',{
        method:'POST', body, keepalive:true, credentials:'omit', referrerPolicy:'no-referrer',
        headers:{'Content-Type':'text/plain'}, redirect:'error'
      }).catch(()=>{});
    } catch { /* La medición nunca debe impedir una consulta. */ }
  }
  function track(source, form) {
    measure('click',source,form);
    try {
      if (typeof window.gtag !== 'function') return;
      window.gtag('event', 'whatsapp_click', {link_placement: source, page_path: location.pathname});
      if (window.wecConversion) window.gtag('event', 'conversion', {send_to:window.wecConversion, value:1, currency:'ARS'});
    } catch { /* WhatsApp también funciona si se bloquean las etiquetas. */ }
  }

  // Usar las mismas opciones, valores y tarifas del HTML para los controles de WEC.
  // Los select quedan como alternativa si el navegador no admite los diálogos.
  const choices = new Map();
  function focusTarget(field) {
    return choices.get(field)?.target() || field;
  }
  function syncChoices(container=document) {
    for (const [select,control] of choices) {
      if (container.contains(select)) control.sync();
    }
  }
  function chooseValue(select, value) {
    if (select.value!==value) {
      select.value=value;
      for (const type of ['input','change']) select.dispatchEvent(new Event(type,{bubbles:true}));
    }
    syncChoices();
  }
  function setupChoices() {
    const popup=$('#wec-picker');
    if (!popup || typeof popup.showModal!=='function') return;
    const title=$('#picker-title',popup);
    const list=$('#picker-list',popup);
    const search=$('.picker-search',popup);
    const empty=$('.picker-empty',popup);
    const other=$('.picker-other',popup);
    const viewport=window.visualViewport;
    let selected,opener,current,alternative,items=[];
    // Los teclados de iOS y Android reducen la parte visible de la ventana.
    function fitKeyboard() {
      if (!viewport || !popup.open || search.hidden) return;
      const room=Math.round(viewport.height);
      const keyboard=viewport.scale===1 && innerHeight-room>80;
      popup.classList.toggle('keyboard',keyboard);
      popup.classList.toggle('compact',keyboard && room<275);
      if (keyboard) {
        popup.style.setProperty('--picker-room',Math.max(1,room-8)+'px');
        popup.style.setProperty('--picker-bottom',Math.max(0,innerHeight-room-viewport.offsetTop)+'px');
      }
      if (current) highlight(current);
    }
    const plain=s=>s.toLocaleLowerCase('es').normalize('NFD').replace(/[\u0300-\u036f]/g,'')
      .replace(/[^a-z0-9]+/g,' ').replace(/\bgral\b/g,'general').trim();
    const button=cls=>{
      const el=document.createElement('button');
      el.type='button';
      el.className=cls;
      return el;
    };
    function highlight(node) {
      current?.classList.remove('active');
      current=node;
      list.removeAttribute('aria-activedescendant');
      search.removeAttribute('aria-activedescendant');
      if (!node) return;
      node.classList.add('active');
      list.setAttribute('aria-activedescendant',node.id);
      if (!search.hidden) search.setAttribute('aria-activedescendant',node.id);
      // Desplazar solo la lista. El formulario y el artículo deben conservar su lugar.
      const box=list.getBoundingClientRect(),r=node.getBoundingClientRect();
      if (r.top<box.top) list.scrollTop+=r.top-box.top;
      else if (r.bottom>box.bottom) list.scrollTop+=r.bottom-box.bottom;
    }
    function filter() {
      const keys=plain(search.value).split(' ');
      items=[];
      for (const el of list.children) {
        const words=el.dataset.search.split(' ');
        el.hidden=!keys.every(k=>words.some(word=>word.startsWith(k)));
        if (!el.hidden) items.push(el);
      }
      // Cuando hay un prefijo, priorizarlo y mantener el orden original entre iguales.
      const priority=item=>item.dataset.search.startsWith(keys[0]) ? 0 : 1;
      items.sort((a,b)=>priority(a)-priority(b) || Number(a.dataset.index)-Number(b.dataset.index));
      list.append(...items);
      empty.hidden=items.length>0;
      list.scrollTop=0;
      highlight(items.find(el=>el.getAttribute('aria-selected')==='true')||items[0]);
    }
    function pick(el) {
      if (!el || !selected || !popup.open) return;
      const option=selected.options[Number(el.dataset.index)];
      if (!option || option.disabled) return;
      popup.close();
      chooseValue(selected,option.value);
      focusTarget(selected).focus({preventScroll:true});
    }
    function open(select,trigger) {
      if (select.disabled || popup.open) return;
      selected=select;
      opener=trigger;
      const district=select.name==='partido';
      const many=select.options.length>8;
      title.textContent=district?'Elegí el partido':select.name==='camara'?'Cámara o biodigestor':'Elegí el trabajo';
      search.value='';
      search.hidden=!many;
      search.placeholder=district?'Buscar partido':'Buscar trabajo';
      search.setAttribute('aria-label',search.placeholder);
      list.tabIndex=many ? -1 : 0;
      popup.classList.toggle('searchable',many);
      alternative=null;
      list.replaceChildren();
      for (const option of select.options) {
        if (option.disabled || (!option.value && select.required)) continue;
        const item=document.createElement('div');
        item.id='wec-option-'+option.index;
        item.setAttribute('role','option');
        item.setAttribute('aria-selected',String(option.selected));
        item.dataset.index=option.index;
        if (district && option.value==='Otro partido') alternative=item;
        const group=option.closest('optgroup')?.label;
        if (group) {
          const name=document.createElement('small');
          name.textContent=group;
          item.append(name);
        }
        item.append(document.createTextNode(option.label));
        item.dataset.search=plain(option.label+' '+(group||'')+' '+option.value);
        list.append(item);
      }
      other.hidden=!alternative;
      trigger.setAttribute('aria-expanded','true');
      popup.showModal();
      filter();
      if (many) {
        fitKeyboard();
        viewport?.addEventListener('resize',fitKeyboard);
        viewport?.addEventListener('scroll',fitKeyboard);
      }
      // El teclado móvil se abre solo al tocar el buscador.
      const useSearch=many && !matchMedia('(pointer:coarse)').matches;
      (useSearch?search:list).focus({preventScroll:true});
    }
    other.addEventListener('click',()=>pick(alternative));
    search.addEventListener('input',filter);
    list.addEventListener('click',event=>pick(event.target.closest('[role=option]')));
    popup.addEventListener('close',()=>{
      if (popup.open) return;
      viewport?.removeEventListener('resize',fitKeyboard);
      viewport?.removeEventListener('scroll',fitKeyboard);
      popup.classList.remove('keyboard','compact');
      opener?.setAttribute('aria-expanded','false');
    });
    popup.addEventListener('keydown',event=>{
      if (event.isComposing || event.target.matches('button')) return;
      if (event.key==='Escape') {
        event.preventDefault();
        popup.close();
        return;
      }
      const key=event.key, index=items.indexOf(current);
      if (key==='Enter' || (key===' ' && event.target===list)) {
        event.preventDefault();pick(current);return;
      }
      if (!items.length) return;
      let next;
      if (key==='ArrowDown') next=Math.min(items.length-1,index+1);
      else if (key==='ArrowUp') next=Math.max(0,index-1);
      else if (event.target===list && key==='Home') next=0;
      else if (event.target===list && key==='End') next=items.length-1;
      else if (event.target===list && key.length===1 && !event.altKey && !event.metaKey && !event.ctrlKey) {
        if (!search.hidden) {
          search.focus();
          search.value+=key;
          filter();
          event.preventDefault();
          return;
        }
        next=items.findIndex(el=>el.dataset.search.startsWith(plain(key)));
        if (next<0) return;
      } else return;
      event.preventDefault();
      highlight(items[next]);
    });
    for (const select of $$('.location select, .work-picker select, #surface select, #area-work')) {
      const label=select.getAttribute('aria-labelledby');
      if (select.name==='zona') {
        const group=document.createElement('div');
        group.setAttribute('role','radiogroup');
        group.setAttribute('aria-labelledby',label);
        group.setAttribute('aria-required','true');
        group.className='zone-options';
        const radios=[...select.options].filter(o=>o.value).map(option=>{
          const radio=button('zone-option');
          radio.setAttribute('role','radio');
          radio.dataset.value=option.value;
          const capital=option.value==='Capital Federal';
          radio.textContent=capital?'Capital Federal':'Provincia';
          const sub=document.createElement('small');
          sub.textContent=capital?'CABA':'Buenos Aires';
          radio.append(sub);
          radio.addEventListener('click',()=>chooseValue(select,option.value));
          radio.addEventListener('keydown',event=>{
            if(!['ArrowLeft','ArrowUp','ArrowRight','ArrowDown'].includes(event.key))return;
            event.preventDefault();
            const step=['ArrowLeft','ArrowUp'].includes(event.key)?-1:1;
            const next=radios[(radios.indexOf(radio)+step+radios.length)%radios.length];
            next.click();
            next.focus({preventScroll:true});
          });
          group.append(radio);
          return radio;
        });
        const target=()=>radios.find(el=>el.dataset.value===select.value) || radios[0];
        choices.set(select,{target,sync:()=>{
          const active=target();
          for (const el of radios) {
            el.setAttribute('aria-checked',String(el.dataset.value===select.value));
            el.tabIndex=el===active?0:-1;
            el.disabled=select.disabled;
          }
        }});
        select.after(group);
      } else {
        const trigger=button('choice-trigger');
        trigger.id=(select.id||label)+'-picker';
        trigger.setAttribute('aria-haspopup','dialog');
        trigger.setAttribute('aria-controls',popup.id);
        trigger.setAttribute('aria-expanded','false');
        if (label) trigger.setAttribute('aria-labelledby',label+' '+trigger.id);
        else if (select.labels[0]) select.labels[0].htmlFor=trigger.id;
        if (select.hasAttribute('aria-describedby')) trigger.setAttribute('aria-describedby',select.getAttribute('aria-describedby'));
        trigger.addEventListener('click',()=>open(select,trigger));
        trigger.addEventListener('keydown',event=>{
          if(event.key==='ArrowDown'||event.key==='ArrowUp'){
            event.preventDefault();
            open(select,trigger);
          }
        });
        choices.set(select,{target:()=>trigger,sync:()=>{
          const text=select.selectedOptions[0]?.label || select.options[0].label;
          if(trigger.textContent!==text)trigger.textContent=text;
          trigger.disabled=select.disabled;
          trigger.classList.toggle('empty',select.required && !select.value);
        }});
        select.after(trigger);
      }
      select.hidden=true;
      select.addEventListener('change',()=>choices.get(select).sync());
    }
    syncChoices();
    window.addEventListener('hashchange',()=>syncChoices());
    window.addEventListener('pageshow',()=>syncChoices());
  }

  function clearLocationError(form) {
    const message=$('.place-error',form);
    if (!message || message.hidden) return;
    message.hidden=true;
    for (const node of $$('.location [aria-invalid=true]',form)) {
      node.removeAttribute('aria-invalid');
      node.removeAttribute('aria-errormessage');
    }
  }
  function validateLocation(form) {
    clearLocationError(form);
    const field=$('.location :required:invalid',form);
    if (!field) return true;
    const message=$('.place-error',form);
    const target=focusTarget(field);
    const capital=form.elements.zona.value==='Capital Federal';
    message.id=form.id+'-place-error';
    message.textContent=field.name==='zona'?'Elegí dónde es la obra.':
      field.name==='partido'?'Elegí el partido donde se hace la obra.':
      capital?'Ingresá el barrio de la obra.':form.elements.partido.value==='Otro partido'?
      'Ingresá la localidad y el partido.':'Ingresá la localidad de la obra.';
    const holder=field.closest('.zone-field,.district,.person');
    holder.after(message);
    message.hidden=false;
    target.setAttribute('aria-invalid','true');
    target.setAttribute('aria-errormessage',message.id);
    target.focus({preventScroll:true});
    target.scrollIntoView({block:'center'});
    return false;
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
    syncChoices(form);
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
    syncChoices(quote);
  }
  function quantities() {
    const elements = quote.elements;
    const depth = elements.sinPozo.checked ? 0 : meters(elements.profundidad.value);
    const diameter = !depth || !elements.diametro.value.trim() ? null : meters(elements.diametro.value);
    const pipes = $$('.pipe input',quote).map(input => ({
      meters: meters(input.value,true), price: Number(input.dataset.price), input,
      label: input.name === 'tierra' ? 'sobre tierra' : 'bajo piso o cemento',
      surface: input.name === 'tierra' ? 'en tierra' : 'cemento'
    }));
    const camera = elements.camara.selectedOptions[0];
    const captions={plastica:'Cámara de inspección plástica',cemento:'Cámara de inspección de cemento',septica:'Cámara séptica rectangular en obra',biodigestor:'Instalación de biodigestor'};
    const chamber = {type:camera.value,price:Number(camera.dataset.price),label:captions[camera.value] || camera.textContent};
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
    if (!calculated && step === 'ready') measure('open','calculator',quote);
    calculated = step === 'ready';
    $('#quote-output').hidden = !calculated;
    $('#quote-intro').hidden = step !== 'editing';
    $('#custom-result').hidden = step !== 'custom';
    clearError();
    clearLocationError(quote);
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
      input=focusTarget(input);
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
      wecTicket.prepare(link,{topic:detail.join(', '),section:'Obra a medida',details:detail.join('\n')});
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
    if (!validateLocation(form) || !form.reportValidity()) return;
    const {place,travel,coverage,water} = locationInfo(form);
    const estimate = form === quote ? offer() : null;
    if (form === quote) {
      if (!estimate?.labor) {generate();return;}
      if (travel === null && !coverage) return;
      // Volver a mostrar el importe antes de enviar si el navegador autocompletó datos.
      if ($('#total').textContent!==money(estimate.total)) {renderQuote();return;}
    }
    const text = message({guide:context.guide,...(estimate ? {} : inquiry),
      name:form.elements.nombre.value.trim(),place,description:form.elements.detalle?.value.trim(),
      estimate,date:form.dataset.date,coverage,water});
    track(estimate ? 'calculator' : placement,form);
    window.open(wecTicket.url($('.floating').href,text), '_blank', 'noopener,noreferrer');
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
    clearLocationError(to);
    if (to===direct || calculated) syncLocation(to);
  }
  setupChoices();
  for (const form of [direct,quote].filter(Boolean)) {
    form.noValidate=true;
    const refresh = event => {
      if (['zona','partido','localidad'].includes(event.target.name)) clearLocationError(form);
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
  if (article) {
    const guide=article.textContent.trim();
    for (const link of links) {
      if (link.dataset.topic===guide) wecTicket.prepare(link,{topic:guide,guide,section:document.body.dataset.section});
    }
  }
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
    if (context.guide && typeof data.via==='string' && guidePath.test(data.via)) context.via=data.via;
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
    syncChoices();
    showArea();
  }
  document.addEventListener('click',event=>{
    if (event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const anchor=event.target.closest('a[href]');
    if (!anchor || anchor.target==='_blank') return;
    const url=new URL(anchor.getAttribute('href'),document.baseURI);
    if (url.origin!==location.origin || url.pathname===location.pathname) return;
    if (!/\/servicios\/[a-z0-9-]+\/$|\/piscinas\/calculadora\/$/.test(url.pathname) &&
        !/^#(?:presupuesto|calcular-(?:camara|biodigestor|inspeccion|tendido|pozo-y-camara)|muestras|medidas|medir-(?:revoque|ceramico|porcelanato|patio))$/.test(url.hash)) return;
    const district=anchor.dataset.district || areaPage?.dataset.district || context.district;
    const guide=article?.textContent.trim() || context.guide;
    if (!district && !guide) return;
    const town=areaPicker ? [...areaPicker.list.options].find(o=>o.value===areaPicker.value.trim())?.value :
      anchor.dataset.town || context.town;
    try {
      const via=article ? canonicalPath() : context.via;
      sessionStorage.setItem(handoff,JSON.stringify({target:url.pathname+url.hash,until:Date.now()+300000,district,town,guide,via}));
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
    $('#compute').addEventListener('click',generate);
    const returnToWork=()=>{
      const input=quote.elements.sinPozo.checked ? focusTarget(quote.elements.camara) : $('#depth');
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
        const target = focusTarget($(':invalid', $('#customer')) || $('#quote [type=submit]'));
        target.focus({preventScroll:true});
        target.scrollIntoView({block:'center'});
        return;
      }
      const custom=(placement==='floating' || placement==='contact') && quote && !$('#custom-result').hidden;
      inquiry = wecTicket.read(custom ? $('#custom-result a') : link);
      const {topic,summary}=inquiry;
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
      clearLocationError(direct);
      syncLocation(direct);
      modal.showModal();
      measure('open',placement,direct);
      const note=direct.elements.detalle;
      if (!note.value) {
        note.style.removeProperty('min-height');
        if (note.scrollHeight>note.clientHeight+1) note.style.minHeight=(note.scrollHeight+3)+'px';
      }
      const firstEmpty=$(':required:invalid',direct);
      const initial=focusTarget(firstEmpty || direct.elements.detalle || direct.elements.zona);
      // Evitar que el teclado tape los datos de la consulta al abrirla en el celular.
      (initial.matches('input,textarea') && matchMedia('(pointer:coarse)').matches ? $('.close',modal) : initial).focus({preventScroll:true});
      modal.scrollTop=0;
    }));
    alternate?.addEventListener('click',() => modal.close());
  }

  // Con modificadores, botón central o sin soporte de diálogo, el enlace
  // puede salir directamente. El clic normal ya se canceló para abrir el formulario.
  function directClick(event) {
    if (event.defaultPrevented || event.button !== (event.type==='auxclick' ? 1 : 0)) return;
    const link=event.target.closest('a.wa-link');
    if (link?.origin==='https://wa.me' && link.pathname===$('.floating').pathname) measure('click','directo');
  }
  document.addEventListener('click',directClick);
  document.addEventListener('auxclick',directClick);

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
  // En navegadores sin grupos nativos de <details> mantenemos una sola respuesta.
  for (const block of $$('.faq')) {
    const questions=$$('details',block);
    for (const item of questions) item.addEventListener('toggle',()=>{
      if (item.open) for (const other of questions) if (other!==item && other.open) other.open=false;
    });
  }
  const strip = $('.announcement-bar');
  const pauseStrip = $('.pause-strip');
  pauseStrip.addEventListener('click',()=>{
    const paused=strip.classList.toggle('stopped');
    pauseStrip.textContent=paused?'Reanudar':'Pausar';
    pauseStrip.setAttribute('aria-label', paused?'Reanudar avisos':'Pausar avisos');
  });

  // La referencia queda fija aunque el mismo enlace se acomode en el encabezado.
  // Medirla en lugar del botón evita un bucle de cambios de posición.
  const bubble = $('.floating');
  const home = $('.wa-rest');
  const controls = $$(
    'main .actions, main .button, .slide-control.next, .slide-nav, .studio, .measure,' +
    '.faq .wrap, .filters, .cya, .article-image figcaption, .local-photo figcaption, .toc,' +
    '.local-brief, .other-local, .other-work, .local-reads, .local-end, .works-menu,' +
    '.basin-notes nav, .region-map, .area-finder, .area-shortcuts, .map-source a, .work-sources,' +
    '.local-office a, .area-neighbors nav, #quote, #pool-quote, .custom-quote, .search-box,' +
    '.work-choices, .footer nav, main a:not(.button), .reading .article-body, .section-head, main p, main h2, main h3,' +
    '.article-header h1, .article-lead, main h1, .local-intro, .contact-section, .info-body');
  if (bubble && home) {
    let frame, nearby=controls, pressed=false, scrolling;
    const mouse=matchMedia('(hover:hover)');
    function positionChat() {
      frame=0;
      if (pressed) return;
      const docked=bubble.classList.contains('docked');
      // Una vez arriba, esperar a que termine el gesto y no mover un botón por tocar.
      if (docked && (scrolling || (mouse.matches && bubble.matches(':hover')) || bubble.matches(':focus-visible'))) return;
      const spot=home.getBoundingClientRect();
      const margin=docked ? 48 : 5;
      const obstructed = menu.open || nearby.some(el => {
        if (el.closest('[inert]')) return false;
        const rect=el.getBoundingClientRect();
        return rect.width && rect.height && rect.right>spot.left-5 && rect.left<spot.right+5 &&
          rect.bottom>spot.top-margin && rect.top<spot.bottom+margin;
      });
      bubble.classList.toggle('docked',obstructed);
    }
    function refresh() {
      if (!frame) frame=requestAnimationFrame(positionChat);
    }
    if ('IntersectionObserver' in window && controls.length>24) {
      const visible=new Set();
      const observer=new IntersectionObserver(entries=>{
        for (const entry of entries) {
          if (entry.isIntersecting) visible.add(entry.target);
          else visible.delete(entry.target);
        }
        nearby=[...visible];
        refresh();
      },{rootMargin:'180px 0px'});
      controls.forEach(control=>observer.observe(control));
    }
    bubble.addEventListener('pointerdown',()=>{pressed=true});
    for(const event of ['pointerup','pointercancel','blur']) {
      window.addEventListener(event,()=>{if(pressed){pressed=false;refresh();}});
    }
    bubble.addEventListener('pointerleave',refresh);
    bubble.addEventListener('blur',refresh);
    menu.addEventListener('toggle',refresh);
    window.addEventListener('scroll',()=>{
      clearTimeout(scrolling);
      scrolling=setTimeout(()=>{scrolling=0;refresh();},300);
      refresh();
    },{passive:true});
    window.addEventListener('resize',refresh);
    window.addEventListener('pageshow',refresh);
    if ('ResizeObserver' in window) new ResizeObserver(refresh).observe(document.body);
    positionChat();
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
