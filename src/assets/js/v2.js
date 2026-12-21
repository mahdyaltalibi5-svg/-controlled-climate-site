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

/* v2.1: word-by-word headline reveals, stat count-up, quiet sticky bar near the end */
(() => {
  'use strict';
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce || !('IntersectionObserver' in window)) return;

  // split headings into masked words, keeping <em>/<br>
  const split = el => {
    let i = 0;
    const walk = node => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const parts = n.textContent.split(/(\s+)/);
          const frag = document.createDocumentFragment();
          parts.forEach(p => {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            const w = document.createElement('span'); w.className = 'x-w';
            const inner = document.createElement('span'); inner.textContent = p;
            inner.style.setProperty('--i', i++);
            w.appendChild(inner); frag.appendChild(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') {
          walk(n);
        }
      });
    };
    walk(el);
    el.classList.add('x-split');
  };
  const heads = document.querySelectorAll('.x-h2, .x-final__t, .page--inner .phead h1');
  heads.forEach(split);
  const hio = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('is-split-in'); hio.unobserve(e.target); }
  }), { threshold: 0.2 });
  heads.forEach(h => hio.observe(h));

  // count-up stats
  const nums = document.querySelectorAll('.x-stat strong, .x-rating__num');
  const cio = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    cio.unobserve(e.target);
    const el = e.target, raw = el.textContent.trim();
    const m = raw.match(/^(\$?)(\d+(?:\.\d+)?)$/);
    if (!m) return;
    const pre = m[1], end = parseFloat(m[2]), dec = (m[2].split('.')[1] || '').length;
    const t0 = performance.now(), dur = 1400;
    const tick = now => {
      const k = Math.min(1, (now - t0) / dur), ease = 1 - Math.pow(1 - k, 4);
      el.textContent = pre + (end * ease).toFixed(dec);
      if (k < 1) requestAnimationFrame(tick); else el.textContent = raw;
    };
    requestAnimationFrame(tick);
  }), { threshold: 0.6 });
  nums.forEach(n => cio.observe(n));

  // the floating call bar steps aside when the big phone CTA or footer is on screen
  const ends = document.querySelectorAll('.x-final, .ftr');
  const seen = new Set();
  const eio = new IntersectionObserver(es => {
    es.forEach(e => e.isIntersecting ? seen.add(e.target) : seen.delete(e.target));
    document.body.classList.toggle('x-quiet-bar', seen.size > 0);
  }, { threshold: 0.15 });
  ends.forEach(el => eio.observe(el));
})();
