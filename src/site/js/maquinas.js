/* Máquinas: galería, escala real, comparador, elegir por negocio, navegación de la página. Sin librerías. */
(() => {
  const q = (s, r = document) => r.querySelector(s), qa = (s, r = document) => [...r.querySelectorAll(s)];
  if (!q('.mq')) return;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fmt = n => String(n);

  /* ---------- galería: deslizar (móvil) o elegir miniatura ---------- */
  const gal = q('.mq-gal');
  if (gal) {
    const track = q('.mq-track', gal), slides = qa('.mq-slide', gal), thumbs = qa('.mq-thumb', gal);
    let cur = 0;
    const play = k => slides.forEach((s, i) => {
      const v = q('video', s);
      if (!v) return;
      if (i !== k) { v.pause(); return; }
      if (!v.src) {
        const slow = navigator.connection && (navigator.connection.saveData || /2g/.test(navigator.connection.effectiveType || ''));
        v.src = innerWidth < 760 || slow ? v.dataset.srcSm : v.dataset.src;
      }
      if (RM) { v.controls = true; return; }  // con movimiento reducido no arranca solo
      const p = v.play(); if (p && p.catch) p.catch(e => { if (e && e.name === 'NotAllowedError') v.controls = true; });  // AbortError: solo se cambió de foto
    });
    const mark = k => { cur = k; thumbs.forEach((t, i) => t.setAttribute('aria-current', i === k ? 'true' : 'false')); play(k); };
    const go = k => {
      k = (k + slides.length) % slides.length;
      track.scrollTo({ left: slides[k].offsetLeft, behavior: RM ? 'auto' : 'smooth' });
      mark(k);
    };
    thumbs.forEach((t, i) => t.addEventListener('click', e => { e.preventDefault(); go(i); }));
    track.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); }
    });
    let raf = 0;
    track.addEventListener('scroll', () => {
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => {
        const k = Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
        if (k !== cur && slides[k]) mark(k);
      });
    }, { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(([en]) => { if (!en.isIntersecting) play(-1); else play(cur); }, { threshold: .25 }).observe(track);
    // las fotos fuera de la vista se cargan cuando la página ya está lista
    const warm = () => qa('img[loading=lazy]', track).forEach(i => { i.loading = 'eager'; });
    if (document.readyState === 'complete') setTimeout(warm, 800); else addEventListener('load', () => setTimeout(warm, 800));
  }

  /* ---------- a escala real: cambiar de capacidad ---------- */
  const sc = q('.mq-scale');
  if (sc) {
    const fig = q('.mq-sc-m', sc), chips = qa('.mq-chip', sc), out = k => qa(`[data-o="${k}"]`, sc.closest('section'));
    chips.forEach(ch => ch.addEventListener('click', e => {
      e.preventDefault();
      const d = ch.dataset;
      chips.forEach(c => c.setAttribute('aria-current', c === ch ? 'true' : 'false'));
      fig.style.setProperty('--w', d.w);
      fig.style.setProperty('--h', d.h);
      const img = q('img', fig);
      if (img) img.alt = img.alt.replace(/LX\d+-[A-Z]+/, d.model);
      out('h').forEach(el => { el.textContent = fmt(d.h); });
      out('w').forEach(el => { el.textContent = fmt(d.w); });
      out('d').forEach(el => { el.textContent = fmt(d.d); });
      out('kg').forEach(el => { el.textContent = fmt(d.kg); });
      out('m2').forEach(el => { el.textContent = d.m2; });
      out('n').forEach(el => { el.textContent = fmt(d.n); });
      out('model').forEach(el => { el.textContent = d.model; });
      out('link').forEach(el => { el.href = ch.getAttribute('href'); });
      out('tall').forEach(el => { el.hidden = +d.h <= 2030; });
    }));
  }

  /* ---------- comparador de la gama ---------- */
  const cmp = q('.mq-cmp');
  if (cmp) {
    const t = q('table', cmp), chips = qa('.mq-chip', cmp), diff = q('#mqDiff', cmp), n = +cmp.dataset.n;
    const start = n <= 3 ? [...Array(n).keys()] : innerWidth < 700 ? [0, n - 1] : [0, Math.floor((n - 1) / 2), n - 1];
    const on = new Set(start);
    const apply = () => {
      chips.forEach(c => c.setAttribute('aria-pressed', on.has(+c.dataset.col) ? 'true' : 'false'));
      qa('[data-col]', t).forEach(el => el.classList.toggle('off', !on.has(+el.dataset.col)));
      let grp = null, any = false;
      const close = () => { if (grp) grp.classList.toggle('empty', !any); };
      qa('tbody tr', t).forEach(tr => {
        if (tr.classList.contains('mq-g')) { close(); grp = tr; any = false; q('th', tr).colSpan = on.size + 1; return; }
        const vals = qa('td', tr).filter(td => on.has(+td.dataset.col)).map(td => td.textContent.trim());
        const same = new Set(vals).size <= 1;
        tr.classList.toggle('same', same);
        if (!same) any = true;
      });
      close();
      t.classList.toggle('only-diff', !!(diff && diff.checked));
    };
    chips.forEach(c => c.addEventListener('click', () => {
      const k = +c.dataset.col;
      if (on.has(k)) { if (on.size > 1) on.delete(k); } else on.add(k);
      apply();
    }));
    if (diff) diff.addEventListener('change', apply);
    apply();
  }

  /* ---------- elegir por negocio (hub) ---------- */
  const pick = q('.mq-pick');
  if (pick) {
    const bz = qa('[data-plan]', q('.mq-pick-c', pick)), sz = qa('[data-size]', q('.mq-pick-c', pick)), panels = qa('.mq-plan', pick);
    let plan = 'autoservicio', biz = 'Lavandería autoservicio', size = (sz.find(b => b.getAttribute('aria-pressed') === 'true') || sz[0]).dataset.size;
    const show = () => {
      bz.forEach(b => b.setAttribute('aria-pressed', b.dataset.plan === plan && b.dataset.biz === biz ? 'true' : 'false'));
      sz.forEach(b => b.setAttribute('aria-pressed', b.dataset.size === size ? 'true' : 'false'));
      panels.forEach(p => {
        const hit = p.dataset.plan === plan && p.dataset.size === size;
        p.hidden = !hit;
        if (hit) { const btn = q('[data-quiz]', p); if (btn) btn.dataset.quiz = biz; }
      });
    };
    bz.forEach(b => b.addEventListener('click', () => { plan = b.dataset.plan; biz = b.dataset.biz; show(); }));
    sz.forEach(b => b.addEventListener('click', () => { size = b.dataset.size; show(); }));
  }

  /* ---------- ficha en móvil: primeras filas y botón para ver todo ---------- */
  const spec = q('.mq-spec-t');
  if (spec && innerWidth < 760) {
    const rows = qa('tbody tr', spec);
    if (rows.length > 12) {
      spec.classList.add('mq-cut');
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'btn btn-line mq-more-btn';
      b.textContent = `Ver la ficha completa (${rows.filter(r => !r.classList.contains('grp')).length} datos)`;
      b.addEventListener('click', () => { spec.classList.remove('mq-cut'); b.remove(); });
      q('table', spec).after(b);
    }
  }

  /* ---------- navegación de la página: sección activa ----------
     La activa es la última sección cuyo borde superior ya pasó bajo la barra pegajosa (sin retrasos de IntersectionObserver). */
  const nav = q('.mq-nav');
  if (nav) {
    const links = qa('.mq-nav-l a', nav);
    const secs = links.map(a => document.getElementById(a.getAttribute('href').slice(1)));
    let last = -1, tick = 0;
    const spy = () => {
      tick = 0;
      const line = nav.getBoundingClientRect().bottom + 24;
      let k = -1;
      secs.forEach((sec, i) => { if (sec && sec.getBoundingClientRect().top <= line) k = i; });
      if (k === last) return;
      last = k;
      links.forEach((a, i) => a.classList.toggle('on', i === k));
      const a = links[k], box = a && a.parentElement;
      if (a && box.scrollWidth > box.clientWidth) box.scrollTo({ left: Math.max(0, a.offsetLeft - 24), behavior: RM ? 'auto' : 'smooth' });
    };
    addEventListener('scroll', () => { if (!tick) tick = requestAnimationFrame(spy); }, { passive: true });
    addEventListener('resize', spy);
    spy();
  }
})();
