// Solo en las guías. Los enlaces del estudio no pasan por el formulario de WEC.
(() => {
  const panel = document.querySelector('.cya');
  if (!panel) return;
  const slides = [...panel.querySelectorAll('[data-notice]')];
  const dots = [...panel.querySelectorAll('.cya-dots button')];
  const pause = panel.querySelector('.cya-pause');
  const bubble = document.querySelector('.floating');
  const header = document.getElementById('header');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const delay = 10000;
  let index = slides.findIndex(slide => slide.getAttribute('aria-hidden') === 'false');
  let paused = reduced.matches;
  let visible = false, hover = false, touching = false, timer = null;

  function canRotate() {
    return visible && !paused && !hover && !touching && !document.hidden &&
      !document.querySelector('dialog[open], .mobile-nav[open]') &&
      !panel.querySelector('.cya-stage :focus, .cya-dots :focus-visible');
  }

  function schedule() {
    clearTimeout(timer);
    if (canRotate()) timer = setTimeout(() => {
      if (canRotate()) show(index + 1);
    }, delay);
  }

  function show(next) {
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.setAttribute('aria-hidden', String(i !== index));
      slide.toggleAttribute('inert', i !== index);
      dots[i].setAttribute('aria-pressed', String(i === index));
    });
    schedule();
  }

  function setPaused(value) {
    paused = value;
    pause.toggleAttribute('data-paused', value);
    pause.textContent = value ? 'Reanudar' : 'Pausar';
    pause.setAttribute('aria-label', pause.textContent + ' anuncios');
    schedule();
  }

  dots.forEach((dot, i) => {
    dot.addEventListener('click', () => show(i));
    dot.addEventListener('keydown', event => {
      if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
      event.preventDefault();
      show(i + (event.key === 'ArrowLeft' ? -1 : 1));
      dots[index].focus({preventScroll:true});
    });
  });
  pause.addEventListener('click', () => setPaused(!paused));
  reduced.addEventListener('change', () => setPaused(reduced.matches));

  panel.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse') { hover = true; schedule(); }
  });
  panel.addEventListener('pointerleave', () => { hover = false; schedule(); });
  panel.addEventListener('pointerdown', () => { touching = true; schedule(); });
  function release() {
    if (touching) { touching = false; schedule(); }
  }
  window.addEventListener('pointerup', release);
  window.addEventListener('pointercancel', release);
  panel.addEventListener('focusin', schedule);
  panel.addEventListener('focusout', () => queueMicrotask(schedule));
  document.addEventListener('visibilitychange', schedule);
  const overlays = new MutationObserver(schedule);
  document.querySelectorAll('dialog, .mobile-nav').forEach(el =>
    overlays.observe(el, {attributes:true, attributeFilter:['open']})
  );

  // También funciona en pantallas más bajas que el propio anuncio.
  let frame = 0;
  function measure() {
    frame = 0;
    const box = panel.getBoundingClientRect();
    const top = Math.max(0, header.getBoundingClientRect().bottom);
    const seen = Math.min(innerHeight, box.bottom) - Math.max(top, box.top);
    const inView = seen > 0 && seen >= Math.min(box.height, innerHeight - top) / 2;
    if (inView !== visible) { visible = inView; schedule(); }
    // No dejar que el teléfono flotante de WEC tape un enlace del estudio.
    const b = bubble.getBoundingClientRect();
    bubble.classList.toggle('cya-clear', box.right > b.left - 5 && box.left < b.right + 5 &&
      box.bottom > b.top - 5 && box.top < b.bottom + 5);
  }
  function refresh() {
    if (!frame) frame = requestAnimationFrame(measure);
  }
  window.addEventListener('scroll', refresh, {passive:true});
  window.addEventListener('resize', refresh);
  window.addEventListener('pageshow', refresh);
  if ('ResizeObserver' in window) new ResizeObserver(refresh).observe(panel);

  setPaused(paused);
  panel.classList.add('ready');
  measure();
})();
