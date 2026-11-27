/* Sectores: calculadora de kilos al día y equipo (misma lógica que sx_size en src/sections/sectores.py),
   buscador y vista previa del hub. Sin librerías. */
(() => {
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const fmtn = n => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
const fmt1 = x => { if (x < 10) { const t = x.toFixed(1).replace('.', ','); return t.endsWith(',0') ? t.slice(0, -2) : t; } return fmtn(x); };
/* ряд машин в реальном масштабе: если не влезает по ширине, уменьшаем масштаб (не меньше 0,04 px на мм) */
const fitLine = el => {
  if (!el || !el.offsetParent) return;
  let px = 0.11; el.style.setProperty('--sx-pl', px + 'px');
  for (let i = 0; i < 4 && el.scrollWidth > el.clientWidth + 1 && px > 0.04; i++) {
    px = Math.max(0.04, px * el.clientWidth / el.scrollWidth * 0.98); el.style.setProperty('--sx-pl', px.toFixed(4) + 'px');
  }
};
const fitAll = () => $$('.sx-line').forEach(fitLine);
addEventListener('resize', fitAll); addEventListener('load', fitAll); fitAll();

/* ---------- calculadora ---------- */
const calc = $('.sx-calc[data-cfg]');
if (calc && window.LMX) {
  const cfg = JSON.parse(calc.dataset.cfg), S = cfg.S;
  const SHORT = { w: 'lavadora', ds: 'secadora', dd: 'secadora doble', wd: 'columna' };
  const M = {}; window.LMX.cats.forEach(c => c.models.forEach(m => { M[m.model] = { c, m }; }));
  const ids = cfg.inputs.map(i => i.id);
  const f = new Function(...ids, 'return (' + cfg.expr + ');');
  const ins = $$('input[data-k]', calc);
  const pick = (need, list, units = 1, maxn = 6) => {
    const ms = [...list].sort((a, b) => M[a].m.kg - M[b].m.kg);
    for (let n = 1; n <= maxn; n++) for (const i of ms) if (n * M[i].m.kg * units >= need - 1e-9) return [n, i, false];
    return [maxn, ms[ms.length - 1], true];
  };
  const name = id => `${SHORT[M[id].c.id]} ${M[id].m.load}`;
  const line = equip => equip.map(([n, id]) => {
    const { c, m } = M[id], imgs = Array.from({ length: Math.min(n, 4) }, () =>
      `<img src="${c.front}" alt="" width="${Math.round(m.h * .12 * c.ar)}" height="${Math.round(m.h * .12)}">`).join('');
    return `<a class="sx-mach" href="${m.url}" style="--h:${m.h}"><span class="sx-mach-imgs">${imgs}${n > 4 ? `<span class="sx-more">+${n - 4}</span>` : ''}${n > 1 ? `<span class="sx-x sx-x-m">×${n}</span>` : ''}</span>`
      + `<span class="sx-mach-cap"><b>${n} × ${name(id)}</b><span>${id}</span></span></a>`;
  }).join('');
  const out = k => $(`[data-o="${k}"]`, calc);
  let last = '';
  function run(touched) {
    const v = {};
    ins.forEach(el => {
      v[el.dataset.k] = +el.value;
      const p = (el.value - el.min) / (el.max - el.min) * 100; el.style.setProperty('--p', p + '%');
      const o = out('in-' + el.dataset.k); if (o) o.textContent = +el.value >= 1000 ? fmtn(+el.value) : String(el.value).replace('.', ',');
    });
    let kg = 0; try { kg = Math.max(0, +f(...ids.map(i => v[i]))) || 0; } catch (_) {}
    const cyc = Math.max(1, Math.floor(v.horas * 60 / S.cycle_min));
    const [n, w, over] = pick(kg / (cyc * S.fill), cfg.washers);
    const equip = [[n, w]], wkg = n * M[w].m.kg;
    if (cfg.dryers.length) {
      const units = M[cfg.dryers[0]].c.id === 'dd' ? 2 : 1;
      const [dn, d] = pick(wkg * S.dry_ratio, cfg.dryers, units); equip.push([dn, d]);
    }
    const use = Math.min(kg / (wkg * cyc * S.fill), 1.5) || 0;
    out('kg').textContent = fmt1(kg);
    out('kg2').textContent = fmt1(kg); out('eq2').textContent = equip.map(([k, id]) => `${k}\u00a0×\u00a0${id.replace('-', '\u2011')}`).join(' + ');
    out('loads').textContent = fmt1(kg ? kg / (M[w].m.kg * S.fill) : 0);
    out('cycles').textContent = cyc;
    out('use').textContent = Math.round(Math.min(use, 1) * 100);
    $('.sx-drum', calc).style.setProperty('--lvl', Math.round(Math.min(use, 1) * 100));
    out('over').hidden = !over;
    const key = JSON.stringify(equip);
    if (key !== last) {
      last = key;
      out('line').innerHTML = line(equip); fitLine(out('line'));
      out('list').innerHTML = equip.map(([k, id]) => `<li><a href="${M[id].m.url}"><b>${k} ×</b> ${name(id)} <span>${id}</span></a></li>`).join('');
    }
    const txt = equip.map(([k, id]) => `${k} × ${id}`).join(', ');
    const msg = `Sector: ${cfg.name}. Mi cálculo: ${fmt1(kg)} kg al día. Equipo orientativo: ${txt}.`;
    $$('.sx [data-quiz][data-equip]').forEach(b => {
      b.dataset.equip = key;
      if (b.classList.contains('sx-calc-cta')) b.dataset.msg = msg;
      if (touched === true) b.dataset.for = 'Según tu cálculo de kilos al día.'; // hero y final, tras mover la calculadora
    });
  }
  ins.forEach(el => el.addEventListener('input', () => run(true)));
  run(false);
}

/* ---------- equipo por metros del local ---------- */
const sizes = $$('.sx-size');
sizes.forEach(b => b.addEventListener('click', () => {
  sizes.forEach(x => x.setAttribute('aria-pressed', x === b));
  $$('.sx-plan').forEach(p => { p.hidden = p.dataset.i !== b.dataset.i; });
  fitAll();
  // hero y final piden precio del mismo conjunto que se ve en la calculadora
  const cta = $(`.sx-plan[data-i="${b.dataset.i}"] [data-quiz]`);
  if (cta) $$('.sx-hero [data-quiz], .sx-final [data-quiz]').forEach(x => { x.dataset.equip = cta.dataset.equip; x.dataset.for = cta.dataset.for; x.dataset.msg = cta.dataset.msg; });
}));

/* ---------- hub: buscador, filtros y vista previa ---------- */
const find = $('#sxFind');
if (find) {
  const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim();
  const rows = $$('.sx-ix-row'), grps = $$('.sx-ix-grp'), chips = $$('.sx-chip'), empty = $('.sx-empty');
  rows.forEach(r => { r._k = norm(r.dataset.k); });
  let g = '';
  function filter() {
    const q = norm(find.value).split(/\s+/).filter(Boolean);
    let shown = 0;
    rows.forEach(r => { const ok = (!g || r.dataset.g === g) && q.every(w => r._k.includes(w)); r.hidden = !ok; if (ok) shown++; });
    grps.forEach(x => { x.hidden = !$$('.sx-ix-row', x).some(r => !r.hidden); });
    empty.hidden = shown > 0;
  }
  find.addEventListener('input', filter);
  chips.forEach(c => c.addEventListener('click', () => {
    g = c.dataset.g; chips.forEach(x => x.setAttribute('aria-pressed', x === c)); filter();
  }));
  const peek = $('.sx-ix-peek'), pm = $('.sx-peek-media'), pt = $('.sx-peek-t');
  const show = r => {
    if (!peek || !r || r._on) return; rows.forEach(x => { x._on = false; }); r._on = true;
    const th = $('.sx-ix-thumb', r).cloneNode(true);
    $$('img', th).forEach(i => i.removeAttribute('loading'));
    pm.replaceChildren(...th.childNodes);
    pt.textContent = `${$('.sx-ix-name', r).textContent}: ${$('.sx-ix-wash', r).textContent.toLowerCase()}.`;
  };
  rows.forEach(r => { r.addEventListener('mouseenter', () => show(r)); r.addEventListener('focusin', () => show(r)); });
  if (matchMedia('(min-width: 980px)').matches) show(rows[0]);
  if (peek && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting && !en.target.hidden) show(en.target); }),
      { rootMargin: '-45% 0px -50% 0px' });
    rows.forEach(r => io.observe(r));
  }
}
})();
