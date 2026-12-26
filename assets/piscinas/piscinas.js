(() => {
  const studio = document.querySelector('.studio');
  if (!studio) return;
  const link = studio.querySelector('.wa-link');
  const selected = {};
  const preview = studio.querySelector('.pool-view');
  const views = studio.querySelector('.pool-views');
  const tabs = [...views.querySelectorAll('button')];
  tabs.forEach((btn,i) => btn.addEventListener('click',() => {
    tabs.forEach(tab => tab.setAttribute('aria-pressed',String(tab === btn)));
    preview.classList.toggle('close-up',i === 1);
    preview.setAttribute('preserveAspectRatio',i ? 'xMidYMid slice' : 'xMidYMid meet');
  }));
  views.hidden = false;

  function update() {
    const label = selected.revestimiento + ' · Borde ' + selected.borde.toLocaleLowerCase('es');
    studio.querySelector('#selection').textContent = label;
    link.dataset.topic = 'Muestrario de WEC Piscinas · ' + label;
    const url = new URL(link.href);
    url.searchParams.set('text','Hola, me contacto desde WEC Construcciones. Quiero consultar por la renovación de mi piscina. Me interesa esta combinación del muestrario. ' + label + '.');
    link.href = url.href;
  }
  // En la columna móvil, mantener a la vista tanto el dibujo como la muestra elegida.
  function showCombination(item) {
    if (!matchMedia('(max-width:850px)').matches) return;
    const top = document.querySelector('.header').offsetHeight + 6;
    if (preview.getBoundingClientRect().top >= top) return;
    const hidden = top - studio.querySelector('.preview').getBoundingClientRect().top;
    const room = innerHeight - item.getBoundingClientRect().bottom - 8;
    if (room > 0) window.scrollBy(0, -Math.min(room, hidden));
  }
  for (const group of studio.querySelectorAll('.samples')) {
    const type = group.dataset.choice;
    const row = group.querySelector('.swatches');
    const items = [...row.children];
    const image = studio.querySelector(type === 'borde' ? '#edge-image' : '#tile-image');
    let index = items.findIndex(btn => btn.getAttribute('aria-pressed') === 'true');
    function choose(n) {
      index = (n+items.length)%items.length;
      items.forEach((btn,i)=>{
        btn.setAttribute('aria-pressed',String(i===index));
        btn.tabIndex = i===index ? 0 : -1;
      });
      const item = items[index];
      group.querySelector('.finish').textContent = item.querySelector('span').textContent;
      selected[type] = item.dataset.name;
      const sample = item.querySelector('img');
      image.setAttribute('href',sample.dataset.texture || sample.getAttribute('src'));
    }
    row.addEventListener('keydown',event=>{
      const cols = getComputedStyle(row).gridTemplateColumns.split(' ').length;
      const targets = {ArrowLeft:index-1, ArrowRight:index+1, Home:0, End:items.length-1,
        ArrowUp:index-cols, ArrowDown:index+cols};
      if (!Object.hasOwn(targets,event.key)) return;
      event.preventDefault();
      const next = targets[event.key];
      if ((event.key==='ArrowUp' && next < 0) || (event.key==='ArrowDown' && next >= items.length)) return;
      choose(next);
      items[index].focus();
      update();
      showCombination(items[index]);
    });
    items.forEach((btn,i)=>btn.addEventListener('click',()=>{
      choose(i);
      update();
      showCombination(btn);
    }));
    choose(index);
  }
  update();
})();
