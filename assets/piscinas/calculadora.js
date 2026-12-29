'use strict';

// Pileta rectangular sin escalones. La pendiente se supone lineal sobre el largo.
function poolInterior(length, width, shallow, deep, prices) {
  if (![length,width,shallow,deep].every(n=>Number.isFinite(n)&&n>0) ||
      !Array.isArray(prices) || prices.length!==3 || !prices.every(n=>Number.isSafeInteger(n)&&n>0) ||
      prices[1]<prices[0] || deep<shallow || Math.min(length,width)<1 || Math.max(length,width)>30 ||
      shallow<0.3 || deep>4 || deep-shallow>length+1e-10) return null;
  const bottom = Math.hypot(length,deep-shallow)*width;
  const sides = (length+width)*(shallow+deep);
  const area = bottom+sides;
  return {bottom,sides,area,costs:prices.map(rate=>Math.round(area*rate+1e-7))};
}

if (typeof module!=='undefined') module.exports = poolInterior;
if (typeof document!=='undefined') (() => {
  const form=document.getElementById('pool-quote');
  const {largo,ancho,bajo,alto}=form.elements;
  const prices=form.dataset.costs.split(',').map(Number);
  const out=document.getElementById('pool-out');
  const hint=document.getElementById('basin-hint');
  const fields=[largo,ancho,bajo,alto];
  const link=form.querySelector('.wa-link');
  const title=link.dataset.topic;
  const clear=form.querySelector('.clear-measures');
  const same=[...document.querySelectorAll('.wa-link')].filter(el=>el.dataset.topic===title);
  const amount=n=>n.toLocaleString('es-AR',{maximumFractionDigits:2});
  const meters=input=>/^(?:\d{1,3}(?:[.,]\d{1,2})?|[.,]\d{1,2})$/.test(input.value.trim())?Number(input.value.trim().replace(',','.')):NaN;
  function update(){
    const [l,w,a,b]=fields.map(meters);
    const max=alto.value.trim()?b:a;
    const valid=poolInterior(l,w,a,max,prices);
    const any=fields.some(el=>el.value.trim());
    clear.hidden=!any;
    const incomplete=[largo,ancho,bajo].some(el=>!el.value.trim());
    const invalid=fields.filter(el=>el.value.trim() && !(meters(el)>0));
    const reversed=!!alto.value.trim() && b<a;
    const limits=fields.filter((el,i)=>{
      const n=meters(el);
      return Number.isFinite(n) && (i<2 ? n<1 || n>30 : n<0.3 || n>4);
    });
    const steep=max-a>l+1e-10;
    const mark=new Set(invalid);
    if (!invalid.length && reversed) mark.add(alto);
    for (const el of fields) el.setAttribute('aria-invalid',String(mark.has(el)));
    let tip='';
    if (invalid.length) tip='Ingresá medidas mayores a cero, con hasta dos decimales. Por ejemplo, 1,50 m.';
    else if (reversed) tip='La profundidad mayor debe ser igual o superior a la menor.';
    else if (any && incomplete) tip='Completá largo, ancho y profundidad menor.';
    else if (limits.length || steep) tip='Con estas medidas necesitás una cotización a medida. Podés enviarlas por WhatsApp.';
    hint.textContent=tip;
    hint.classList.toggle('has-error',!!mark.size);
    out.hidden=!valid;
    if(!valid) {
      for (const node of out.querySelectorAll('.basin-total,.basin-detail,dd')) node.textContent='';
    }
    const dim=n=>amount(n)+' m';
    for(const [id,n,tag] of [['length',l,'Largo'],['width',w,'Ancho'],['depth',a,'Profundidad'],['face',max,'Pared lateral']]){
      document.getElementById('basin-'+id).textContent=valid?(id==='face'?'Hasta '+dim(n):dim(n)):tag;
    }
    let topic=title, summary='', surface;
    if(valid) {
      const {area,bottom,sides,costs:[low,high,tiles]}=valid;
      const painting='$'+amount(low)+' a $'+amount(high);
      out.querySelector('.basin-total').textContent=amount(area)+' m² de superficie interior';
      out.querySelector('.basin-detail').textContent=amount(bottom)+' m² de fondo y '+amount(sides)+' m² de paredes, aprox.';
      document.getElementById('pool-paint').textContent=painting;
      document.getElementById('pool-tiles').textContent='$'+amount(tiles);
      const depth=a===max?dim(a):dim(a)+' a '+dim(max);
      surface={kind:'pool',dimensions:dim(l)+' × '+dim(w)+' · Profundidad de '+depth,
        area:'Superficie interior aprox. de '+amount(area)+' m²',costs:valid.costs,date:form.dataset.date};
      summary='Pileta de hormigón de '+dim(l)+' × '+dim(w)+', profundidad '+depth+
        '. Superficie estimada de '+amount(area)+' m²';
      topic=summary+'. Mano de obra provisoria en pesos ('+form.dataset.date+'). Pintura '+painting+
        ' o colocación de venecitas $'+amount(tiles)+'. Materiales, reparaciones previas y traslado aparte';
    } else if (!incomplete && !invalid.length && !reversed) {
      topic='Consulta a medida por pileta de '+dim(l)+' × '+dim(w)+' y profundidad de '+dim(a)+' a '+dim(max);
    }
    link.lastChild.textContent=topic!==title?'Consultar por estas medidas':'Consultar sin medidas';
    link.removeAttribute('aria-label');
    for (const anchor of same) {
      wecTicket.prepare(anchor,{topic,summary,surface,section:'Piscinas'});
    }
  }
  clear.addEventListener('click',()=>{
    fields.forEach(el=>{el.value=''});
    update();
    largo.focus();
  });
  form.addEventListener('input',update);
  form.addEventListener('change',update);
  form.addEventListener('submit',e=>{
    e.preventDefault();
    update();
    (form.querySelector('[aria-invalid=true]') || fields.slice(0,3).find(el=>!el.value.trim()) || link).focus();
  });
  window.addEventListener('pageshow',update);
  update();
})();
