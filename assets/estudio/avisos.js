// Solo en las guías. Los enlaces del estudio no pasan por el formulario de WEC.
(() => {
  const panel = document.querySelector('.cya');
  if (!panel) return;
  const slides = [...panel.querySelectorAll('[data-notice]')];
  const dots = [...panel.querySelectorAll('.cya-dots button')];
  const pause = panel.querySelector('.cya-pause');
  const bubble = document.querySelector('.floating');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const delay = 6000;
  let index = slides.findIndex(slide => slide.getAttribute('aria-hidden') === 'false');
  let paused = reduced.matches;
  let hover = false, touching = false, timer = null;

  // El reloj sigue corriendo aunque el lector pase de largo o vuelva a subir.
  function schedule() {
    clearInterval(timer);
    if (paused || document.hidden) return;
    timer = setInterval(() => {
      if (hover || touching || document.querySelector('dialog[open], .mobile-nav[open]')) return;
      if (panel.querySelector('.cya-stage :focus-visible, .cya-dots :focus-visible')) return;
      show(index + 1);
    }, delay);
  }

  function show(next) {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.setAttribute('aria-hidden', String(i !== index));
      slide.toggleAttribute('inert', i !== index);
      dots[i].setAttribute('aria-pressed', String(i === index));
    });
  }

  function setPaused(value) {
    paused = value;
    pause.toggleAttribute('data-paused', value);
    pause.textContent = value ? 'Reanudar' : 'Pausar';
    pause.setAttribute('aria-label', pause.textContent + ' anuncios');
    schedule();
  }

  dots.forEach((dot, i) => {
    dot.addEventListener('click', () => { show(i); schedule(); });
    dot.addEventListener('keydown', event => {
      if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
      event.preventDefault();
      show(i + (event.key === 'ArrowLeft' ? -1 : 1));
      schedule();
      dots[index].focus({preventScroll:true});
    });
  });
  pause.addEventListener('click', () => setPaused(!paused));
  reduced.addEventListener('change', () => setPaused(reduced.matches));

  // Al desplazar el artículo, el aviso puede pasar bajo un cursor quieto.
  panel.addEventListener('pointermove', event => {
    if (event.pointerType === 'mouse' && (event.movementX || event.movementY)) hover = true;
  });
  panel.addEventListener('pointerleave', () => { hover = false; });
  panel.addEventListener('pointerdown', () => { touching = true; });
  function release() { touching = false; }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  document.addEventListener('visibilitychange', schedule);

  let frame = 0;
  function measure() {
    frame = 0;
    const box = panel.getBoundingClientRect();
    // No dejar que el teléfono flotante de WEC tape un enlace del estudio.
    const b = bubble.getBoundingClientRect();
    bubble.classList.toggle('cya-clear', box.right > b.left - 5 && box.left < b.right + 5 &&
      box.bottom > b.top - 5 && box.top < b.bottom + 5);
  }
  function refresh() {
    if (!frame) frame = requestAnimationFrame(measure);
  }
  window.addEventListener('scroll', () => {
    hover = false;
    refresh();
  }, {passive:true});
  window.addEventListener('resize', refresh);
  window.addEventListener('pageshow', refresh);
  if ('ResizeObserver' in window) new ResizeObserver(refresh).observe(panel);

  setPaused(paused);
  panel.classList.add('ready');
  measure();
})();
