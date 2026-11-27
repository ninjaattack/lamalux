/* Franquicia Flander: simulador con plano del local (vista desde arriba) y cuenta del mes.
   Todo se calcula en el navegador con los datos que pone el usuario. Máquinas: equipos orientativos (window.LMX.plans). */
(() => {
const fr = document.querySelector('main.fr');
if (!fr) return;
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;

// vídeos: aparecen suavemente cuando empiezan a reproducirse (la carga perezosa la hace app.js)
fr.querySelectorAll('video.lazyv').forEach(v => v.addEventListener('playing', () => v.classList.add('on'), { once: true }));

// gráfico del sector: las barras crecen una vez al entrar en pantalla
fr.querySelectorAll('.fr-chart').forEach(ch => {
  if (RM || !('IntersectionObserver' in window)) return;
  ch.classList.add('pre');
  new IntersectionObserver(([en], io) => { if (en.isIntersecting) { io.disconnect(); requestAnimationFrame(() => ch.classList.remove('pre')); } }, { threshold: .35 }).observe(ch);
});

const sim = document.getElementById('frSim');
if (!sim) return;
const L = window.LMX || {};
const $ = id => document.getElementById(id);
const fmt = n => String(Math.round(Math.abs(n))).replace(/\B(?=(\d{3})+(?!\d))/g, '.');
const eur = n => (n < 0 ? '−' : '') + fmt(n) + ' €';
const eur2 = n => n.toLocaleString('es-ES', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' €';
const dec = (n, k = 1) => n.toLocaleString('es-ES', { minimumFractionDigits: k, maximumFractionDigits: k });
const num = n => (n % 1 ? dec(n, 1) : String(n));

const MODEL = {};
(L.cats || []).forEach(c => c.models.forEach(m => { MODEL[m.model] = { c: c.id, w: m.w, d: m.d }; }));
const PLAN = (L.plans || {}).autoservicio || {};
const bracket = m => m < 40 ? 'Menos de 40 m²' : m < 80 ? 'De 40 a 80 m²' : m <= 150 ? 'De 80 a 150 m²' : 'Más de 150 m²';

const IDS = ['frM', 'frU', 'frR', 'frPW', 'frPD', 'frD', 'frS', 'frO'];
const el = {}; IDS.forEach(i => { el[i] = $(i); });
if (IDS.some(i => !el[i])) return;
const out = {
  frM: v => v + ' m²', frU: num, frR: eur, frPW: eur2, frPD: eur2, frD: v => v + ' %', frS: eur, frO: eur,
};
const paint = e => e.style.setProperty('--p', ((e.value - e.min) / (e.max - e.min) * 100) + '%');

/* ---------- plano ---------- */
const NS = 'http://www.w3.org/2000/svg', svg = $('frPlan');
const mk = (tag, attrs, parent) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); if (parent) parent.appendChild(n); return n; };
const txt = (s, attrs, parent) => { const t = mk('text', attrs, parent); t.textContent = s; return t; };
const defs = mk('defs', {}, svg);
const grad = mk('radialGradient', { id: 'frGlow' }, defs);
mk('stop', { offset: '0', 'stop-color': '#fff', 'stop-opacity': '.95' }, grad);
mk('stop', { offset: '.45', 'stop-color': '#8EA0FF', 'stop-opacity': '.9' }, grad);
mk('stop', { offset: '1', 'stop-color': '#232ED1', 'stop-opacity': '.55' }, grad);
const gRoom = mk('g', {}, svg), gMach = mk('g', {}, svg);
let lastKey = '';
const SMP = matchMedia('(max-width: 700px)');
const fs = n => (SMP.matches ? Math.round(n * 1.55) : n) + 'px';

function expand(items, fam) {
  const r = [];
  items.forEach(([n, id]) => { const m = MODEL[id]; if (m && m.c === fam) for (let k = 0; k < n; k++) r.push({ id, w: m.w / 1000, d: m.d / 1000 }); });
  return r;
}

function draw(m, items, U) {
  const RATIO = 1.6, wm = Math.sqrt(m / RATIO), dm = wm * RATIO; // fachada (vertical) y fondo (horizontal), en metros
  const AX0 = 70, AX1 = 508, AY0 = 12, AY1 = 258;
  const S = Math.min((AX1 - AX0) / dm, (AY1 - AY0) / wm);
  const W = dm * S, H = wm * S, x0 = AX0 + (AX1 - AX0 - W) / 2, y0 = AY0 + (AY1 - AY0 - H) / 2;
  gRoom.textContent = '';
  mk('rect', { class: 'wall', x: x0, y: y0, width: W, height: H }, gRoom);
  // escaparate de cristal a la calle (izquierda) y puerta
  const dw = Math.min(1.0 * S, H * .3), dy = y0 + H / 2 - dw / 2;
  mk('line', { class: 'glass', x1: x0, y1: y0 + 2, x2: x0, y2: dy }, gRoom);
  mk('line', { class: 'glass', x1: x0, y1: dy + dw, x2: x0, y2: y0 + H - 2 }, gRoom);
  mk('rect', { x: x0 - 2, y: dy, width: 4, height: dw, fill: '#0C1033' }, gRoom);
  mk('path', { class: 'door', d: `M${x0} ${dy} L${x0 + dw} ${dy} A${dw} ${dw} 0 0 1 ${x0} ${dy + dw}` }, gRoom);
  // cotas
  const cx = x0 - 16, cy = y0 + H + 16;
  mk('path', { class: 'dim', d: `M${cx} ${y0}V${y0 + H}M${cx - 5} ${y0}H${cx + 5}M${cx - 5} ${y0 + H}H${cx + 5}` }, gRoom);
  txt(dec(wm) + ' m', { class: 'dimt', style: 'font-size:' + fs(12), x: cx - 6, y: y0 + H / 2, 'text-anchor': 'middle', transform: `rotate(-90 ${cx - 6} ${y0 + H / 2})` }, gRoom);
  mk('path', { class: 'dim', d: `M${x0} ${cy}H${x0 + W}M${x0} ${cy - 5}V${cy + 5}M${x0 + W} ${cy - 5}V${cy + 5}` }, gRoom);
  txt(dec(dm) + ' m', { class: 'dimt', style: 'font-size:' + fs(12), x: x0 + W / 2, y: cy + (SMP.matches ? 22 : 15), 'text-anchor': 'middle' }, gRoom);
  const clx = cx - (SMP.matches ? 32 : 26);
  txt('calle', { class: 'lbl', style: 'font-size:' + fs(11), x: clx, y: y0 + H / 2, 'text-anchor': 'middle', transform: `rotate(-90 ${clx} ${y0 + H / 2})` }, gRoom);
  // escala: 1 metro
  const sx = AX1 - S, sy = 290;
  mk('path', { class: 'dim', d: `M${sx} ${sy}H${AX1}M${sx} ${sy - 4}V${sy + 4}M${AX1} ${sy - 4}V${sy + 4}` }, gRoom);
  txt('1 m', { class: 'lbl', style: 'font-size:' + fs(11), x: sx - 6, y: sy + 4, 'text-anchor': 'end' }, gRoom);

  // máquinas: lavadoras en la pared de arriba, secadoras dobles en la de abajo; si no caben, isla central
  const key = items.map(x => x.join('×')).join(',');
  const pop = key !== lastKey && lastKey !== ''; lastKey = key;
  gMach.textContent = '';
  gMach.setAttribute('class', pop && !RM ? 'pop' : '');
  svg.style.setProperty('--t', (14 / Math.max(U, .5)).toFixed(2) + 's');
  const gap = .06 * S, start = x0 + 1.5 * S, end = x0 + W - .15 * S;
  const ws = expand(items, 'w'), ds = expand(items, 'dd');
  let k = 0;
  const place = (list, wall) => {
    let x = start, row = 0;
    list.forEach(u => {
      const w = u.w * S, d = u.d * S;
      if (x + w > end) { x = start; row++; }
      const y = wall === 'top' ? y0 + .1 * S + row * (d + .9 * S) : y0 + H - .1 * S - d - row * (d + .9 * S);
      const g = mk('g', { class: 'm ' + (u.id.endsWith('-DD') ? 'md' : 'mw'), style: `--k:${k++}` }, gMach);
      mk('rect', { x: x, y: y, width: w, height: d, rx: 2 }, g);
      const r = Math.min(w, d) * .34, ccx = x + w / 2, ccy = y + d / 2;
      if (u.id.endsWith('-DD')) {
        mk('circle', { cx: ccx, cy: ccy, r: r }, g);
        mk('circle', { class: 'in', cx: ccx, cy: ccy, r: r * .62 }, g);
      } else {
        mk('circle', { class: 'drum', cx: ccx, cy: ccy, r: r }, g);
        mk('circle', { class: 'ring', cx: ccx, cy: ccy, r: r * .72 }, g);
      }
      x += w + gap;
    });
  };
  place(ws, 'top'); place(ds, 'bottom');
  // mesa de doblar y superficie
  const fx = x0 + 1.5 * S, fw = W - 1.5 * S; // suelo libre, después de la entrada
  const tw = Math.min(1.8 * S, fw * .26), th = .7 * S, tx = fx + fw * .74 - tw / 2, ty = y0 + H / 2 - th / 2;
  if (H > 4.2 * S) {
    mk('rect', { class: 'tbl', x: tx, y: ty, width: tw, height: th, rx: 2 }, gMach);
    txt('mesa', { class: 'lbl', style: 'font-size:' + fs(11), x: tx + tw / 2, y: ty + th / 2 + (SMP.matches ? 6 : 4), 'text-anchor': 'middle' }, gMach);
  }
  txt(m + ' m²', { class: 'area', style: 'font-size:' + fs(30), x: fx + fw * .3, y: y0 + H / 2 + (SMP.matches ? 15 : 10), 'text-anchor': 'middle' }, gMach);
  return { W: ws.length, DD: ds.length };
}

/* ---------- cuenta ---------- */
const shown = {}, tw = {};
function tween(id, v, neg) {
  const node = $(id); if (!node) return;
  cancelAnimationFrame(tw[id]); const from = shown[id] ?? v, t0 = performance.now(), d = RM ? 0 : 380;
  const step = t => { const k = d ? Math.min(1, (t - t0) / d) : 1, e = 1 - Math.pow(1 - k, 3), x = from + (v - from) * e;
    shown[id] = x; const tx = eur(k < 1 ? Math.round(x / 10) * 10 : Math.round(v)); node.textContent = tx;
    const mir = $('frM' + id.slice(2)); if (mir) mir.textContent = tx; if (k < 1) tw[id] = requestAnimationFrame(step); };
  tw[id] = requestAnimationFrame(step);
}

const cta = sim.querySelector('[data-quiz]'), beTxt = $('frBe'), mark = $('frBeMark'), fU = el.frU.closest('.fr-f');
function calc() {
  const v = {}; IDS.forEach(i => { v[i] = +el[i].value; $(i + 'o').textContent = out[i](v[i]); paint(el[i]); });
  const m = v.frM, U = v.frU, items = PLAN[bracket(m)] || [];
  const { W, DD } = draw(m, items, U);
  const per = v.frPW + v.frD / 100 * v.frPD, rev = W * U * 30 * per, cost = v.frR + v.frS + v.frO, left = rev - cost;
  const be = W && per ? cost / (W * 30 * per) : 0;
  tween('frRev', rev); tween('frCost', cost); tween('frLeft', left);
  $('frLeft').closest('div').classList.toggle('neg', left < 0);
  const ml = $('frMLeft'); if (ml) ml.parentElement.classList.toggle('neg', left < 0);
  // barra: 100 % = lo mayor entre ingresos y gastos
  const tot = Math.max(rev, cost) || 1, bar = $('frBar');
  [['rent', v.frR], ['sup', v.frS], ['oth', v.frO], ['ok', Math.max(left, 0)], ['neg', Math.max(-left, 0)]]
    .forEach(([c, x]) => { bar.querySelector('.' + c).style.width = (x / tot * 100).toFixed(2) + '%'; });
  const kn = sim.querySelector('.fr-key .neg'), ko = sim.querySelector('.fr-key .ok');
  if (kn) kn.hidden = left >= 0; if (ko) ko.hidden = left < 0;
  // punto de equilibrio en la regla de lavados
  const mn = +el.frU.min, mx = +el.frU.max, bx = (be - mn) / (mx - mn);
  if (mark) {
    mark.hidden = !(be >= mn && be <= mx);
    mark.style.setProperty('--bx', Math.max(0, Math.min(1, bx)));
  }
  el.frU.style.setProperty('--be', (Math.max(0, Math.min(1, bx)) * 100).toFixed(1) + '%');
  fU.classList.toggle('below', U < be);
  const un = $('frUn'); if (un) un.textContent = be > mx ? `Con estos gastos no cubres costes ni con ${mx} lavados al día.`
    : `Ejemplo prudente. La marca negra en la regla: cubres gastos desde ${dec(be)} lavados.`;
  beTxt.classList.toggle('warn', U < be);
  beTxt.innerHTML = be > mx
    ? `Con estos gastos harían falta <b>más de ${mx}</b> lavados al día por lavadora. Revisa el alquiler, los gastos o los precios.`
    : `Con estos gastos, cubres costes a partir de <b>${dec(be)}</b> lavados al día por lavadora.` + (U < be ? ' Ahora estás por debajo.' : '');
  const eq = `${W} lavadoras y ${DD} secadoras dobles`;
  $('frEq').innerHTML = `Máquinas de ejemplo para ${m} m²: <b>${eq}</b>.`;
  $('frPlanT').textContent = `Plano de ejemplo: local de ${m} m² con ${eq}`;
  if (cta) {
    cta.dataset.msg = `Hola, quiero información sobre la franquicia Flander. Mi cálculo: local de ${m} m², ${W} lavadoras, ${num(U)} lavados al día, `
      + `lavado ${eur2(v.frPW)}, secado ${eur2(v.frPD)}, alquiler ${eur(v.frR)}, gastos ${eur(cost)} al mes.`;
    cta.dataset.equip = JSON.stringify(items);
  }
}
// móvil: la línea fija de totales aparece solo cuando los totales del plano salen de la pantalla
const mini = sim.querySelector('.fr-mini'), sums = sim.querySelector('.fr-sum');
if (mini && sums && 'IntersectionObserver' in window) {
  mini.classList.add('idle');
  new IntersectionObserver(([en]) => mini.classList.toggle('idle', en.isIntersecting || en.boundingClientRect.top > 0), { threshold: 0, rootMargin: '-136px 0px 0px 0px' }).observe(sums);
}
let raf = 0;
IDS.forEach(i => el[i].addEventListener('input', () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(calc); }));
calc();
})();
