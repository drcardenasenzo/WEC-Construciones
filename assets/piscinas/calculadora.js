'use strict';

// Pileta rectangular sin escalones. La pendiente se supone lineal sobre el largo.
function poolInterior(length, width, shallow, deep, prices) {
  if (![length,width,shallow,deep].every(n=>Number.isFinite(n)&&n>0) ||
      !Array.isArray(prices) || prices.length!==3 || !prices.every(n=>Number.isSafeInteger(n)&&n>0) ||
      prices[1]<prices[0] || deep<shallow || Math.min(length,width)<1 || Math.max(length,width)>30 ||
      shallow<0.3 || deep>4 || deep-shallow>length) return null;
  const bottom = Math.hypot(length,deep-shallow)*width;
  const sides = (length+width)*(shallow+deep);
  const area = bottom+sides;
  return {bottom,sides,area,costs:prices.map(rate=>Math.round(area*rate))};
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
  const same=[...document.querySelectorAll('.wa-link')].filter(el=>el.dataset.topic===title);
  const amount=n=>n.toLocaleString('es-AR',{maximumFractionDigits:2});
  const meters=input=>/^(?:\d{1,3}(?:[.,]\d{1,2})?|[.,]\d{1,2})$/.test(input.value.trim())?Number(input.value.trim().replace(',','.')):NaN;
  function update(){
    const [l,w,a,b]=fields.map(meters);
    const max=alto.value.trim()?b:a;
    const valid=poolInterior(l,w,a,max,prices);
    const any=fields.some(el=>el.value.trim());
    let invalid=false;
    for(const el of fields){
      const err=!!el.value.trim() && !(meters(el)>0);
      el.setAttribute('aria-invalid',String(err));
      invalid ||= err;
    }
    const incomplete=[largo,ancho,bajo].some(el=>!el.value.trim());
    hint.textContent=valid || !any?'':invalid?'Usá medidas positivas en metros. Podés escribir hasta dos decimales con punto o coma.':
      incomplete?'Completá largo, ancho y profundidad menor.':
      max<a?'La profundidad mayor no puede ser menor que la primera.':'Para esas medidas, consultanos por un cálculo a medida.';
    out.hidden=!valid;
    const dim=n=>amount(n)+' m';
    for(const [id,n,tag] of [['length',l,'Largo'],['width',w,'Ancho'],['depth',a,'Profundidad'],['face',max,'Pared lateral']]){
      document.getElementById('basin-'+id).textContent=valid?(id==='face'?'Hasta '+dim(n):dim(n)):tag;
    }
    let topic=title;
    if(valid) {
      const {area,bottom,sides,costs:[low,high,tiles]}=valid;
      const painting='$'+amount(low)+' a $'+amount(high);
      out.querySelector('.basin-total').textContent=amount(area)+' m² de superficie interior';
      out.querySelector('.basin-detail').textContent=amount(bottom)+' m² de fondo y '+amount(sides)+' m² de paredes, aprox.';
      document.getElementById('pool-paint').textContent=painting;
      document.getElementById('pool-tiles').textContent='$'+amount(tiles);
      topic='Pileta de hormigón de '+dim(l)+' × '+dim(w)+', profundidad '+(a===max?dim(a):dim(a)+' a '+dim(max))+
        '. Superficie estimada de '+amount(area)+' m². Mano de obra provisoria en diciembre de 2026. Pintura '+painting+
        ' o colocación de venecitas $'+amount(tiles)+'. Materiales, reparaciones previas y traslado aparte';
    } else if (!incomplete && !invalid && max>=a) {
      topic='Consulta a medida por pileta de '+dim(l)+' × '+dim(w)+' y profundidad de '+dim(a)+' a '+dim(max);
    }
    link.lastChild.textContent=valid?'Consultar por estas medidas':'Consultar por WhatsApp';
    link.removeAttribute('aria-label');
    for (const anchor of same) {
      anchor.dataset.topic=topic;
      const url=new URL(anchor.href);
      url.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Mi consulta es sobre '+topic+'.');
      anchor.href=url.href;
    }
  }
  form.addEventListener('input',update);
  form.addEventListener('submit',e=>{e.preventDefault();update();link.focus()});
  window.addEventListener('pageshow',update);
  update();
  form.hidden=false;
})();
