/* Раздел /zonas/: подсказки на карте, Google Maps по клику, поиск города, сортировка таблицы. */
(() => {
  const maps = document.querySelectorAll('.zn-map');
  if (!maps.length && !document.querySelector('.zn-table,.zn-find')) return;
  const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

  /* точки хаба идут в том же порядке, что ссылки индекса: подсказка и переход берутся из ссылки */
  const idxLinks = [...document.querySelectorAll('.zn-idx a[data-p]')];
  const hubDots = [...document.querySelectorAll('.zn-map.hub .hubdots circle')];
  const dotLink = new Map(hubDots.map((c, k) => [c, idxLinks[k]]));
  const fmt = n => (+n).toLocaleString('es-ES');
  const tipOf = el => {
    if (dotLink.has(el)) { const a = dotLink.get(el); return a ? [a.textContent, fmt(a.dataset.p) + ' habitantes'] : null; }
    const t = el.closest('[data-tip]');
    return t ? t.dataset.tip.split('|') : null;
  };
  hubDots.forEach(c => c.addEventListener('click', () => { const a = dotLink.get(c); if (a) location.href = a.href; }));

  /* подсказка над регионом или городом */
  maps.forEach(map => {
    const tip = map.querySelector('.zn-tip');
    if (!tip) return;
    const show = (el, ev) => {
      const d = tipOf(el);
      if (!d) return;
      tip.innerHTML = '';
      const b = document.createElement('b'); b.textContent = d[0]; tip.append(b);
      if (d[1]) { const sp = document.createElement('span'); sp.textContent = d[1]; tip.append(sp); }
      const r = el.getBoundingClientRect(), m = map.getBoundingClientRect();
      const big = !dotLink.has(el) && r.width > 60;
      const x = ev && big ? ev.clientX : r.left + r.width / 2, y = ev && big ? ev.clientY - 6 : r.top;
      tip.style.left = Math.min(Math.max(x - m.left, 80), m.width - 80) + 'px';
      tip.style.top = Math.max(y - m.top, 44) + 'px';
      tip.hidden = false;
    };
    const hide = () => { tip.hidden = true; };
    const move = e => { if (dotLink.has(e.target) || e.target.closest('[data-tip]')) show(e.target, e); else hide(); };
    map.addEventListener('pointerover', move);
    map.addEventListener('pointermove', e => { if (!tip.hidden && e.pointerType === 'mouse') move(e); });
    map.addEventListener('pointerleave', hide);
    map.addEventListener('focusin', e => { if (e.target.closest('[data-tip]')) show(e.target); });
    map.addEventListener('focusout', hide);
  });

  /* подпись у края карты: переворачиваем на другую сторону точки, чтобы не обрезалась (узкие экраны) */
  const fitLabels = () => maps.forEach(map => {
    const m = map.getBoundingClientRect();
    map.querySelectorAll('.zn-lbl').forEach(l => {
      if (getComputedStyle(l).display === 'none') return;
      let r = l.getBoundingClientRect();
      if (r.right > m.right - 2 && !l.classList.contains('l')) l.classList.add('l');
      else if (r.left < m.left + 2 && l.classList.contains('l')) l.classList.remove('l');
      r = l.getBoundingClientRect();
      l.style.marginTop = '';
      if (r.bottom > m.bottom - 2) l.style.marginTop = (m.bottom - 4 - r.bottom) + 'px';
      else if (r.top < m.top + 2) l.style.marginTop = (m.top + 4 - r.top) + 'px';
      l.style.visibility = (r.left < m.left - 1 || r.right > m.right + 1) ? 'hidden' : '';
    });
  });
  fitLabels(); if (document.fonts) document.fonts.ready.then(fitLabels);
  let rz; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(fitLabels, 150); });

  /* Google Maps: iframe грузится только по клику (скорость и cookies) */
  document.addEventListener('click', e => {
    const a = e.target.closest('.zn-gmap');
    if (!a || !a.dataset.embed) return;
    e.preventDefault();
    const map = a.closest('.zn-hero-map').querySelector('.zn-map');
    if (map.querySelector('iframe')) return;
    const f = document.createElement('iframe');
    f.src = a.dataset.embed; f.loading = 'lazy'; f.title = a.textContent; f.referrerPolicy = 'no-referrer-when-downgrade';
    const x = document.createElement('button');
    x.type = 'button'; x.className = 'zn-gclose'; x.textContent = 'Volver al mapa';
    x.addEventListener('click', () => { f.remove(); x.remove(); a.hidden = false; a.focus(); });
    a.hidden = true;
    map.append(f, x);
    x.focus();
  });

  /* поиск города на хабе: подсказки + фильтр списка + точки на карте */
  const q = document.getElementById('znq');
  if (q) {
    const res = document.getElementById('znres');
    const idx = document.querySelector('.zn-idx');
    const none = document.querySelector('.zn-idx-none');
    const links = idxLinks;
    const groups = [...idx.querySelectorAll('details.zn-idx-g')];
    if (matchMedia('(max-width:640px)').matches) groups.forEach(g => { g.open = false; });
    const wasOpen = groups.map(g => g.open);
    links.forEach(a => { a._q = ' ' + norm(a.textContent + ' ' + (a.dataset.a || '')); a._r = a.closest('.zn-idx-g').querySelector('h3').textContent; });
    let sel = -1, hits = [];
    const mark = i => {
      sel = i;
      res.querySelectorAll('a').forEach((a, k) => a.setAttribute('aria-selected', k === i ? 'true' : 'false'));
    };
    const run = () => {
      const v = norm(q.value);
      links.forEach(a => a.classList.remove('hit'));
      idx.querySelectorAll('.zn-idx-g').forEach(g => g.classList.remove('has'));
      hubDots.forEach(d => d.classList.remove('hit'));
      if (!v) { idx.classList.remove('filtering'); groups.forEach((g, k) => { g.open = wasOpen[k]; }); res.hidden = true; none.hidden = true; return; }
      hits = links.filter(a => a._q.includes(' ' + v));
      idx.classList.add('filtering');
      hits.forEach(a => { a.classList.add('hit'); const g = a.closest('.zn-idx-g'); g.classList.add('has'); g.open = true; });
      hubDots.forEach(d => { if (hits.includes(dotLink.get(d))) d.classList.add('hit'); });
      none.hidden = hits.length > 0;
      res.innerHTML = '';
      if (!hits.length) {
        const p = document.createElement('p'); p.textContent = 'Esa ciudad aún no está en la guía. Pide precio igualmente.'; res.append(p);
      }
      hits.slice(0, 6).forEach((a, k) => {
        const li = document.createElement('li'), l = document.createElement('a'), s = document.createElement('span');
        l.href = a.getAttribute('href'); l.textContent = a.textContent; l.setAttribute('role', 'option'); l.id = 'znopt' + k;
        s.textContent = a._r; l.append(s); li.append(l); res.append(li);
      });
      res.hidden = false; mark(hits.length ? 0 : -1);
    };
    q.addEventListener('input', run);
    q.addEventListener('keydown', e => {
      const opts = res.querySelectorAll('a');
      if (e.key === 'ArrowDown' && opts.length) { e.preventDefault(); mark((sel + 1) % opts.length); }
      else if (e.key === 'ArrowUp' && opts.length) { e.preventDefault(); mark((sel - 1 + opts.length) % opts.length); }
      else if (e.key === 'Enter') { e.preventDefault(); if (opts[sel]) location.href = opts[sel].href; }
      else if (e.key === 'Escape') { res.hidden = true; }
    });
    q.closest('form').addEventListener('submit', e => e.preventDefault());
    document.addEventListener('click', e => { if (!e.target.closest('.zn-find')) res.hidden = true; });
    q.addEventListener('focus', () => { if (q.value) res.hidden = false; });
  }

  /* сортировка таблицы городов региона */
  document.querySelectorAll('.zn-table').forEach(t => {
    const body = t.tBodies[0];
    t.querySelectorAll('thead button[data-sort]:not([disabled])').forEach(b => b.addEventListener('click', () => {
      const k = b.dataset.sort;
      const asc = b.getAttribute('aria-sort') === 'descending' ? true : b.getAttribute('aria-sort') === 'ascending' ? false : k === 'name';
      t.querySelectorAll('thead button').forEach(o => o.removeAttribute('aria-sort'));
      b.setAttribute('aria-sort', asc ? 'ascending' : 'descending');
      const rows = [...body.rows];
      rows.sort((x, y) => {
        const a = x.dataset[k], c = y.dataset[k];
        const r = k === 'name' ? a.localeCompare(c, 'es') : (+a) - (+c);
        return asc ? r : -r;
      });
      body.append(...rows);
    }));
  });
})();
