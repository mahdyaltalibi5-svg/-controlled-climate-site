/* v2: scroll reveals + service list photo peek */
(() => {
  'use strict';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const els = document.querySelectorAll('.x-rv');

  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(el => el.classList.add('is-in'));
  } else {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const el = e.target;
        // stagger siblings that enter together
        const sibs = [...el.parentElement.children].filter(c => c.classList.contains('x-rv'));
        const i = Math.max(0, sibs.indexOf(el));
        el.style.transitionDelay = Math.min(i, 6) * 70 + 'ms';
        el.classList.add('is-in');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(el => io.observe(el));
  }

  // floating photo that follows the cursor over the services list (desktop only)
  const peek = document.querySelector('.x-peek');
  const list = document.querySelector('.x-svclist');
  if (peek && list && matchMedia('(hover: hover) and (min-width: 1000px)').matches && !reduce) {
    const img = peek.querySelector('img');
    let x = 0, y = 0, tx = 0, ty = 0, raf = 0;
    const loop = () => {
      x += (tx - x) * 0.18; y += (ty - y) * 0.18;
      peek.style.transform = `translate3d(${x}px, ${y}px, 0)`;
      raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.5 ? requestAnimationFrame(loop) : 0;
    };
    list.addEventListener('pointermove', e => {
      tx = e.clientX + 28; ty = e.clientY - 110;
      if (!raf) raf = requestAnimationFrame(loop);
    });
    list.querySelectorAll('.x-svc').forEach(a => {
      a.addEventListener('pointerenter', e => {
        const src = a.dataset.img;
        if (img.getAttribute('src') !== src) img.setAttribute('src', src);
        if (!peek.classList.contains('is-on')) { x = tx = e.clientX + 28; y = ty = e.clientY - 110; }
        peek.classList.add('is-on');
      });
    });
    list.addEventListener('pointerleave', () => peek.classList.remove('is-on'));
  }
})();
