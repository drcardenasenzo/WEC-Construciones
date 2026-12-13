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

if (typeof module !== 'undefined') module.exports = surface;
if (typeof document !== 'undefined') (() => {
  const form = document.querySelector('#surface');
  const {ancho, segunda, trabajo} = form.elements;
  const label = form.querySelector('#second-label');
  const photo = document.querySelector('.measure-photo img');
  const hint = form.querySelector('.measure-hint');
  const result = form.querySelector('output');
  const contact = form.querySelector('.wa-link');
  const num = value => value.toLocaleString('es-AR', {maximumFractionDigits:4});
  const examples = [
    ['revoque','Revoque de una pared de ladrillo'],
    ['bano','Revestimiento de una pared de baño'],
    ['piso','Piso de porcelanato en un interior'],
    ['patio','Piso de un patio con galería']
  ];
  function render() {
    const isWall = trabajo.selectedIndex < 2;
    label.textContent = isWall ? 'Alto (m)' : 'Largo (m)';
    const [img,alt] = examples[trabajo.selectedIndex];
    const path = '../assets/albanileria/'+img;
    if (photo.getAttribute('src') !== path+'.webp') {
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
    const dims = calc ? ' · '+num(calc.width)+' m × '+num(calc.height)+' m · '+num(calc.area)+' m² aproximados' : '';
    const topic = 'Albañilería · '+trabajo.value+dims;
    contact.dataset.topic = topic;
    contact.lastChild.textContent = calc ? 'Consultar por esta superficie' : 'Consultar sin medidas';
    contact.removeAttribute('aria-label');
    const url = new URL(contact.href);
    url.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Quisiera un presupuesto para '+topic+'.');
    contact.href = url.href;
  }
  form.addEventListener('input',render);
  trabajo.addEventListener('change',render);
  form.addEventListener('submit',event=>{event.preventDefault();render();contact.focus()});
  window.addEventListener('pageshow',render);
  render();
  form.hidden=false;
})();
