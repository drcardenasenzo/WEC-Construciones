// Superficie bruta de un único paño, en metros. La cotización requiere evaluación.
function surface(width, height) {
  function centimeters(value) {
    const normalized = value.trim().replace(',', '.');
    if (!/^(?:\d{1,4}(?:\.\d{1,2})?|\.\d{1,2})$/.test(normalized)) return 0;
    return Math.round(Number(normalized) * 100);
  }
  const x = centimeters(width);
  const y = centimeters(height);
  return x && y ? {width:x/100, height:y/100, area:x*y/10000} : null;
}

function laborRange(area, range) {
  if (!Number.isFinite(area) || area<1 || area>500 || !Array.isArray(range) || range.length!==2 ||
      !range.every(x=>Number.isSafeInteger(x) && x>0) || range[0]>range[1]) return null;
  // Trabajar en cm² evita que un importe terminado en medio peso se redondee hacia abajo.
  const cm2 = Math.round(area * 10000);
  return range.map(rate=>Math.round(cm2*rate/10000));
}
if (typeof module !== 'undefined') {
  module.exports = surface;
  module.exports.laborRange = laborRange;
}
if (typeof document !== 'undefined') (() => {
  const form = document.querySelector('#surface');
  const {ancho, segunda, trabajo} = form.elements;
  const label = form.querySelector('#second-label');
  const photo = document.querySelector('.measure-photo img');
  const hint = form.querySelector('.measure-hint');
  const result = form.querySelector('output');
  const contact = form.querySelector('.wa-link');
  const buttons = [...document.querySelectorAll('.wa-link')].filter(el =>
    el === contact || el.matches('.floating, .header-cta, [data-placement="albanileria-contacto"]'));
  const original = new Map(buttons.map(el=>[el,el.dataset.topic]));
  const clear = form.querySelector('.clear-measures');
  const num = value => value.toLocaleString('es-AR', {maximumFractionDigits:4});
  const examples = [
    ['revoque','Revoque de una pared de ladrillo'],
    ['bano','Revestimiento de una pared de baño'],
    ['piso','Piso de porcelanato en un interior'],
    ['patio','Patio con galería como referencia del lugar de obra']
  ];
  function render() {
    const isWall = trabajo.selectedIndex < 2;
    clear.hidden = !ancho.value && !segunda.value;
    form.querySelector('#selected-work').textContent=trabajo.value+'. Medí una sola '+(isWall?'cara de la pared.':'superficie rectangular.');
    label.textContent = isWall ? 'Alto (m)' : 'Largo (m)';
    const [img,alt] = examples[trabajo.selectedIndex];
    const path = '../assets/albanileria/'+img;
    if (photo.getAttribute('src') !== path+'.webp') {
      const modern=photo.closest('picture')?.querySelector('source[type="image/avif"]');
      const optimized='../assets/opt/albanileria/'+img;
      if (modern) modern.srcset=optimized+'-600.avif 600w, '+optimized+'-960.avif 960w';
      photo.srcset = path+'-sm.webp 600w, '+path+'.webp '+(img==='piso'?1080:1536)+'w';
      photo.src = path+'.webp';
      photo.alt = alt;
    }
    const calc = surface(ancho.value,segunda.value);
    const invalid = [ancho, segunda].filter(el => el.value.trim() && !surface(el.value,'1'));
    for (const input of [ancho, segunda]) input.setAttribute('aria-invalid',String(invalid.includes(input)));
    hint.textContent = invalid.length ? 'Ingresá medidas positivas en metros, con hasta dos decimales. Por ejemplo, 2,45 m.' :
      !calc && (ancho.value.trim() || segunda.value.trim()) ? 'Completá las dos medidas o consultá sin calcular.' : '';
    result.value = calc ? num(calc.area)+' m²' : '— m²';
    const dims = calc ? num(calc.width)+' m × '+num(calc.height)+' m · '+num(calc.area)+' m²' : '';
    const cost = form.querySelector('.surface-cost');
    const limits = calc && calc.width<=500 && calc.height<=500 && laborRange(calc.area,trabajo.selectedOptions[0].dataset.range.split(',').map(Number));
    const values = limits ? '$'+num(limits[0])+' a $'+num(limits[1]) : '';
    cost.hidden=!limits;
    cost.querySelector('strong').textContent=values;
    if (calc && !limits) hint.textContent='Para estas medidas cotizamos en forma personalizada. Podés enviarlas por WhatsApp.';
    const headline = 'Albañilería · '+trabajo.value+(dims ? ' · '+dims+' aproximados' : '');
    const topic = headline+(values?' · Mano de obra provisoria de '+values+' en pesos, sin materiales, traslado, retiro ni preparación ('+form.dataset.date+')':'');
    const surfaceQuote = limits && {kind:'masonry',work:trabajo.value,dimensions:dims+' aprox.',
      costs:limits,date:form.dataset.date};
    contact.lastChild.textContent = calc ? 'Consultar por esta superficie' : 'Consultar sin medidas';
    contact.removeAttribute('aria-label');
    for (const el of buttons) {
      wecTicket.prepare(el,{topic:calc || el===contact ? topic : original.get(el),
        summary:values ? headline : '',surface:surfaceQuote,section:'Albañilería'});
    }
  }
  clear.addEventListener('click',()=>{
    ancho.value=segunda.value='';
    render();
    ancho.focus();
  });
  form.addEventListener('input',render);
  form.addEventListener('change',render);
  form.addEventListener('submit',event=>{event.preventDefault();render();(form.querySelector('[aria-invalid=true]') || (!ancho.value.trim() && ancho) || (!segunda.value.trim() && segunda) || contact).focus()});
  function preset() {
    const option=[...trabajo.options].find(o=>location.hash==='#medir-'+o.dataset.trade);
    if(option) trabajo.selectedIndex=option.index;
    render();
  }
  window.addEventListener('pageshow',render);
  window.addEventListener('hashchange',preset);
  preset();
  form.hidden=false;
})();
