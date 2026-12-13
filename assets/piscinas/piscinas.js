(() => {
  const studio = document.querySelector('.studio');
  if (!studio) return;
  const link = studio.querySelector('.wa-link');
  const selected = {};
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  // Dejar libres los controles de la portada y las muestras en pantallas chicas.
  const bubble = document.querySelector('.floating');
  const controls = [...document.querySelectorAll('.slide-control.next, .swiper-slide .actions, .selector, .contact-section .actions')];
  let frame;
  function clearControls() {
    frame = null;
    const b = bubble.getBoundingClientRect();
    const overlap = controls.some(el => {
      const r = el.getBoundingClientRect();
      return r.right > b.left - 5 && r.left < b.right + 5 && r.bottom > b.top - 5 && r.top < b.bottom + 5;
    });
    bubble.classList.toggle('pool-clear',overlap);
  }
  function refresh() {
    if (!frame) frame = requestAnimationFrame(clearControls);
  }
  window.addEventListener('scroll',refresh,{passive:true});
  window.addEventListener('resize',refresh);
  window.addEventListener('pageshow',refresh);
  if ('ResizeObserver' in window) new ResizeObserver(refresh).observe(studio);
  refresh();
  function update() {
    const label = selected.revestimiento + ' · Borde ' + selected.borde.toLocaleLowerCase('es');
    studio.querySelector('#selection').textContent = label;
    link.dataset.topic = 'Muestrario de WEC Piscinas · ' + label;
    const url = new URL(link.href);
    url.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Quiero consultar por la renovación de mi piscina. Me interesa esta combinación del muestrario. ' + label + '.');
    link.href = url.href;
  }
  for (const group of studio.querySelectorAll('.samples')) {
    const type = group.dataset.choice;
    const row = group.querySelector('.swatches');
    const items = [...row.children];
    const image = studio.querySelector(type === 'borde' ? '#edge-image' : '#tile-image');
    let index = items.findIndex(btn => btn.getAttribute('aria-pressed') === 'true');
    function choose(n, init=false) {
      index = (n+items.length)%items.length;
      items.forEach((btn,i)=>btn.setAttribute('aria-pressed',i===index));
      const item = items[index];
      group.querySelector('.counter').textContent = (index+1)+' / '+items.length;
      selected[type] = item.dataset.name;
      image.setAttribute('href',item.querySelector('img').getAttribute('src'));
      if (!init) {
        row.scrollTo({left:item.offsetLeft-(row.clientWidth-item.offsetWidth)/2,behavior:reduced.matches?'instant':'smooth'});
        update();
      }
    }
    group.querySelector('.back').addEventListener('click',()=>choose(index-1));
    group.querySelector('.forward').addEventListener('click',()=>choose(index+1));
    row.addEventListener('keydown',event=>{
      if (!['ArrowLeft','ArrowRight','Home','End'].includes(event.key)) return;
      event.preventDefault();
      choose(event.key==='Home'?0:event.key==='End'?items.length-1:index+(event.key==='ArrowLeft'?-1:1));
      items[index].focus({preventScroll:true});
    });
    items.forEach((btn,i)=>btn.addEventListener('click',()=>choose(i)));
    choose(index,true);
  }
  update();
})();
