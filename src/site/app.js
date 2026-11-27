/* LamaLux: lógica de todas las páginas. Datos de máquinas en window.LMX (src/build_site.py).
   Cada bloque comprueba que su elemento existe: en las páginas interiores no hay calculadora ni gama. */
(() => {
const D = Object.assign({}, window.LMX, window.LMX_PAGE), $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const SMALL = matchMedia('(max-width: 760px)').matches;
const SUB = document.body.classList.contains('sub');
const WA = t => D.wa + encodeURIComponent(t);
const fmt = n => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); // 4.250
const eur = n => n.toLocaleString('es-ES', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + ' €';

/* analítica: eventos en dataLayer (GA4/GTM los recogen cuando se conecten) */
window.dataLayer = window.dataLayer || [];
const track = (ev, extra = {}) => window.dataLayer.push({ event: ev, ...extra });
// Un clic = un evento. Contactos (WhatsApp, teléfono, email) siempre como contact_* con cta_location = data-ev del botón.
document.addEventListener('click', e => {
  const c = e.target.closest('a[href*="wa.me"], a[href^="tel:"], a[href^="mailto:"]'), tagged = e.target.closest('[data-ev]');
  if (c) {
    const kind = c.href.includes('wa.me') ? 'contact_whatsapp' : c.href.startsWith('tel:') ? 'contact_call' : 'contact_email';
    track(kind, { cta_location: (tagged && tagged.dataset.ev) || 'enlace', page: location.pathname });
  } else if (tagged) track(tagged.dataset.ev, { label: tagged.dataset.label || tagged.textContent.trim().slice(0, 60) });
});
// Código de solicitud (Ref) para cruzar WhatsApp, CRM y Google Ads; marcas de campaña de la URL.
// Se guardan en el navegador solo con consentimiento de publicidad (window.lmxConsent.ads, lo pone el aviso de cookies).
const REF = 'LMX-' + Math.random().toString(36).slice(2, 7).toUpperCase();
const CLICK = {};
(() => {
  const qs = new URLSearchParams(location.search);
  ['gclid', 'gbraid', 'wbraid', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(k => { const v = qs.get(k); if (v) CLICK[k] = v.slice(0, 200); });
  try {
    if (!(window.lmxConsent && window.lmxConsent.ads)) return;
    if (Object.keys(CLICK).length) localStorage.setItem('lmx_click', JSON.stringify({ ...CLICK, ts: Date.now() }));
    const saved = JSON.parse(localStorage.getItem('lmx_click') || 'null');
    if (saved && Date.now() - saved.ts < 90 * 864e5) Object.keys(saved).forEach(k => { if (k !== 'ts' && !CLICK[k]) CLICK[k] = saved[k]; });
  } catch (_) {}
})();
window.LMX_REF = REF;

const markLoaded = () => document.documentElement.classList.add('loaded');
requestAnimationFrame(markLoaded); setTimeout(markLoaded, 120); // rAF no llega en pestañas en segundo plano

/* ---------- cabecera ---------- */
const hdr = $('#hdr'), mbar = $('#mbar'), menuBtn = $('#menuBtn');
const themeMeta = document.querySelector('meta[name=theme-color]');
function onScroll() {
  const y = scrollY;
  const solid = SUB || y > innerHeight * 0.75 - 76;
  if (hdr.classList.contains('solid') !== solid) {
    hdr.classList.toggle('solid', solid);
    if (themeMeta) themeMeta.content = solid ? '#F4F5F7' : '#0C1033'; // цвет полосы браузера = цвет шапки
  }
  if (mbar) mbar.classList.toggle('show', SUB ? y > 200 : y > innerHeight * 0.6);
  // en la portada el botón flotante sale después del primer pantallazo: allí ya hay un WhatsApp
  // en páginas interiores con bloque lateral fijo (que ya lleva WhatsApp) tampoco hace falta
  const aside = innerWidth > 980 && document.querySelector('.aside .cta-box');
  const ch = document.getElementById('chat'); if (ch) ch.classList.toggle('pre', (!SUB && y < innerHeight * 0.8) || !!aside);
}
addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); onScroll();
menuBtn.addEventListener('click', () => { const o = hdr.classList.toggle('open'); menuBtn.setAttribute('aria-expanded', o); });
$$('#nav a').forEach(a => a.addEventListener('click', () => { hdr.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }));

/* ---------- vídeos: cargan solo en pantalla ---------- */
function lazyVideo(v) {
  if (!v || RM) return;
  new IntersectionObserver(([en]) => {
    if (en.isIntersecting) { if (!v.src) v.src = SMALL ? v.dataset.srcSm : v.dataset.src; if (!v.dataset.paused) v.play().catch(() => {}); }
    else v.pause();
  }, { rootMargin: '200px' }).observe(v);
}
const hv = $('#heroVid'), vt = $('#vidToggle');
lazyVideo(hv); lazyVideo($('#portVid'));
$$('video.lazyv').forEach(v => { if (!v.dataset.srcSm) v.dataset.srcSm = v.dataset.src; lazyVideo(v); }); // vídeos de ciudad y de lavanderías reales
if (hv && vt && !RM) {
  vt.hidden = false;
  vt.addEventListener('click', () => {
    const p = !hv.paused; if (p) { hv.pause(); hv.dataset.paused = 1; } else { delete hv.dataset.paused; hv.play(); }
    vt.innerHTML = `<svg><use href="#i-${p ? 'play' : 'pause'}"/></svg>`; vt.setAttribute('aria-label', p ? 'Reproducir vídeo' : 'Pausar vídeo');
  });
}

/* ---------- red Flander: punto en el mapa <-> fila de la lista; Google Maps solo tras clic ---------- */
$$('.pmap').forEach(pm => {
  const on = (i, v) => pm.querySelectorAll(`[data-i="${i}"]`).forEach(e => e.classList.toggle('on', v));
  pm.querySelectorAll('[data-i]').forEach(e => {
    e.addEventListener('mouseenter', () => on(e.dataset.i, true)); e.addEventListener('mouseleave', () => on(e.dataset.i, false));
    e.addEventListener('focusin', () => on(e.dataset.i, true)); e.addEventListener('focusout', () => on(e.dataset.i, false));
  });
  const bd = pm.querySelector('.pm-board'), bt = pm.querySelector('.pm-load');
  if (bt) bt.addEventListener('click', () => {
    const f = document.createElement('iframe');
    f.src = bd.dataset.maps; f.title = 'Lavanderías Flander en Google Maps'; f.loading = 'lazy';
    bd.appendChild(f); bt.hidden = true; track('maps_open');
  });
});

/* ---------- gama a escala (solo portada) ---------- */
const lineup = $('#lineup'), detail = $('#detail'), stageScroll = $('#stageScroll');
let cat = D.cats[0].id, sel = 0;
const famTabs = $$('.tabs-fam [role=tab]');
function fitScale() {
  // la más alta de la familia en ~420 px y toda la familia en el ancho (en móvil se desliza)
  const c = D.cats.find(c => c.id === cat), maxH = Math.max(...c.models.map(m => m.h));
  const sumW = c.models.reduce((s, m) => s + m.w, 0) + 220 * (c.models.length - 1);
  const byH = (innerWidth < 700 ? 280 : 420) / maxH, byW = (stageScroll.clientWidth - 150) / sumW;
  lineup.style.setProperty('--px', (innerWidth < 700 ? byH : Math.min(byH, byW)).toFixed(4) + 'px');
  lineup.style.setProperty('--top', Math.ceil(maxH / 500) * 500);
}
function ruler() {
  const top = Math.ceil(Math.max(...D.cats.find(c => c.id === cat).models.map(m => m.h)) / 500) * 500;
  let h = `<span class="ruler" aria-hidden="true" style="height:calc(${top} * var(--px))">`;
  for (let mm = 0; mm <= top; mm += 250) {
    const maj = mm % 500 === 0;
    h += `<i class="${maj ? 'maj' : ''}" style="bottom:calc(${mm} * var(--px))"></i>`;
    if (maj) h += `<span style="bottom:calc(${mm} * var(--px))">${mm === 0 ? '0' : (mm / 1000).toLocaleString('es-ES') + ' m'}</span>`;
  }
  return h + '</span>';
}
function renderLineup() {
  const c = D.cats.find(c => c.id === cat);
  lineup.innerHTML = c.models.map((m, i) => `
    <button class="mach" type="button" role="radio" aria-checked="${i === sel}" aria-pressed="${i === sel}" data-i="${i}" style="--h:${m.h}" aria-label="${m.model}, ${m.load}">
      ${m.isNew ? '<span class="tag">Nueva</span>' : ''}
      <span class="dim"><span>${fmt(m.h)} mm</span></span>
      ${m.rpm ? `<span class="rpm">${m.rpm} rpm</span>` : ''}
      <img src="${c.front}" alt="" width="${Math.round(m.h * c.ar)}" height="${m.h}" loading="lazy" decoding="async">
      <span class="cap"><b>${m.load}</b><span>${m.model}</span></span>
    </button>`).join('') + ruler();
  lineup.classList.add('has-sel');
  fitScale();
}
function renderDetail() {
  const c = D.cats.find(c => c.id === cat), m = c.models[sel];
  const label = `${c.single.toLowerCase()} ${m.model} (${m.load})`;
  detail.innerHTML = `
    <div class="detail-photo"><img src="${c.side}" alt="${c.single} LamaLux ${m.model}" loading="lazy"></div>
    <div>
      <p class="kicker">${c.single}${m.isNew ? ', nueva en la gama' : ''}</p>
      <h3 class="h3">${m.load} · ${m.model}</h3>
      <p class="desc">${c.short}</p>
      <dl class="specs">${m.rows.slice(0, 4).map(r => `<div><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join('')}</dl>
      <div class="detail-cta">
        <a class="btn btn-wa" href="${WA('Hola, quiero el precio de la ' + label + '.')}" target="_blank" rel="noopener" data-ev="wa_model" data-label="${m.model}"><svg class="ico"><use href="#i-wa"/></svg>Pedir precio por WhatsApp</a>
        <a class="btn btn-line" href="/#contacto" data-quiz data-msg="Quiero precio de la ${label}." data-biz="${c.biz}" data-ev="cta_model" data-label="${m.model}">Presupuesto</a>
      </div>
      <p class="more"><a class="link" href="${m.url}">Ficha completa del ${m.model}</a><a class="link" href="${WA('Hola, ¿me mandáis un vídeo de la ' + label + ' funcionando?')}" target="_blank" rel="noopener" data-ev="wa_video" data-label="${m.model}">Pedir vídeo funcionando</a></p>
    </div>`;
}
function select(i, focus, spin) {
  sel = i;
  $$('.mach', lineup).forEach((b, k) => { b.setAttribute('aria-pressed', k === i); b.setAttribute('aria-checked', k === i); b.tabIndex = k === i ? 0 : -1; });
  renderDetail();
  const b = $$('.mach', lineup)[i];
  if (focus) b.focus({ preventScroll: true });
  // gesto pequeño: la máquina elegida «centrifuga» un segundo
  if (spin && !RM && b) { b.classList.remove('spin'); void b.offsetWidth; b.classList.add('spin'); clearTimeout(b._t); b._t = setTimeout(() => b.classList.remove('spin'), 1500); }
  if (b && stageScroll.scrollWidth > stageScroll.clientWidth) stageScroll.scrollTo({ left: b.offsetLeft - stageScroll.clientWidth / 2 + b.offsetWidth / 2, behavior: RM ? 'auto' : 'smooth' });
}
function setCat(id, i = 0) {
  cat = id;
  famTabs.forEach(t => {
    const on = t.dataset.cat === id; t.setAttribute('aria-selected', on);
    const bar = t.parentElement; // en móvil las tarjetas se deslizan: la elegida a la vista
    if (on && bar.scrollWidth > bar.clientWidth) bar.scrollTo({ left: t.offsetLeft - 16, behavior: RM ? 'auto' : 'smooth' });
  });
  sel = i; renderLineup(); select(i);
}
if (lineup) {
  lineup.addEventListener('click', e => { const b = e.target.closest('.mach'); if (b) { select(+b.dataset.i, false, true); track('model_select', { label: b.getAttribute('aria-label') }); } });
  lineup.addEventListener('keydown', e => {
    const n = D.cats.find(c => c.id === cat).models.length;
    if (['ArrowRight', 'ArrowDown'].includes(e.key)) { e.preventDefault(); select((sel + 1) % n, true, true); }
    if (['ArrowLeft', 'ArrowUp'].includes(e.key)) { e.preventDefault(); select((sel - 1 + n) % n, true, true); }
  });
  famTabs.forEach(t => t.addEventListener('click', () => { setCat(t.dataset.cat); track('family_select', { label: t.dataset.cat }); }));
  document.addEventListener('click', e => { const a = e.target.closest('[data-show]'); if (!a) return; const [c, i] = a.dataset.show.split(':'); setCat(c, +i || 0); });
  addEventListener('resize', fitScale);
  // /#maquinas-secadoras etc. abre esa familia
  const hashCat = { '#lavadoras': 'w', '#secadoras': 'ds', '#secadoras-dobles': 'dd', '#columnas': 'wd' }[location.hash];
  setCat(hashCat || cat, 0);
}

/* ---------- calculadora ---------- */
if ($('#cW')) {
  const ids = ['cW', 'cU', 'cPW', 'cPD', 'cD']; let shown = 0, tw = 0;
  const paint = el => el.style.setProperty('--p', ((el.value - el.min) / (el.max - el.min) * 100) + '%');
  const tweenTo = v => {
    cancelAnimationFrame(tw); const from = shown, t0 = performance.now(), d = RM ? 0 : 450;
    const step = t => { const k = d ? Math.min(1, (t - t0) / d) : 1, e = 1 - Math.pow(1 - k, 3); shown = from + (v - from) * e;
      $('#rev').textContent = fmt(Math.round(shown / 10) * 10) + ' €'; if (k < 1) tw = requestAnimationFrame(step); };
    tw = requestAnimationFrame(step);
  };
  const calc = () => {
    const W = +$('#cW').value, U = +$('#cU').value, PW = +$('#cPW').value, PD = +$('#cPD').value, Dr = +$('#cD').value / 100;
    $('#oW').textContent = W; $('#oU').textContent = U; $('#oPW').textContent = eur(PW); $('#oPD').textContent = eur(PD); $('#oD').textContent = $('#cD').value + ' %';
    tweenTo(W * U * 30 * (PW + Dr * PD));
    // orientativo: dos tercios de 13 kg, un tercio de 22 kg; una secadora doble 2 × 16 kg por cada dos lavadoras que secan
    const big = Math.floor(W / 3), small = W - big, dd = Math.max(1, Math.ceil(W * Math.max(Dr, .3) / 2));
    const items = [[small, 'LX13-W', 'lavadora 13 kg'], [big, 'LX22-W', 'lavadora 22 kg'], [dd, 'LX16-DD', 'secadora doble 2 × 16 kg']].filter(x => x[0] > 0);
    $('#cfg').innerHTML = items.map(x => `<li><span>${x[0]} × ${x[2]}</span><b>${x[1]}</b></li>`).join('');
    const txt = 'Equipo: ' + items.map(x => `${x[0]} × ${x[1]}`).join(', ') + `. Para ${W} lavadoras y ${U} lavados al día por máquina.`;
    $('#cfgCta').dataset.msg = 'Quiero precio de este equipo. ' + txt;
    $('#cfgCta').dataset.equip = JSON.stringify(items.map(x => [x[0], x[1]])); // el quiz enseña este mismo equipo
    $('#cfgWa').href = WA('Hola, quiero el precio de este equipo LamaLux. ' + txt);
    ids.forEach(i => paint($('#' + i)));
    const mw = D.cats.find(c => c.id === 'w').front.replace('.webp', '-xs.webp'), md = D.cats.find(c => c.id === 'dd').front.replace('.webp', '-xs.webp');
    const key = W + ':' + dd; if ($('#minis').dataset.k === key) return; $('#minis').dataset.k = key;
    $('#minis').innerHTML = Array.from({ length: W }, (_, k) => `<img src="${mw}" alt="" style="animation-delay:${k * 30}ms">`).join('')
      + Array.from({ length: dd }, (_, k) => `<img class="d" src="${md}" alt="" style="animation-delay:${(W + k) * 30}ms">`).join('');
  };
  ids.forEach(i => $('#' + i).addEventListener('input', calc)); calc();
}

/* ---------- tablas por pestañas (ficha técnica) ---------- */
$$('#tblTabs [role=tab]').forEach(t => t.addEventListener('click', () => {
  $$('#tblTabs [role=tab]').forEach(x => x.setAttribute('aria-selected', x === t));
  $$('.tbl-panel').forEach(p => p.hidden = p.id !== t.getAttribute('aria-controls'));
}));

/* ---------- envío de solicitudes ---------- */
async function postLead(via, text, source) {
  // si se configura un endpoint (CRM, Telegram, webhook), la solicitud también llega allí
  if (!D.endpoint) return;
  // text/plain + no-cors: «простой» запрос без preflight, его принимает и Google Apps Script (deploy/leads_google_sheet.gs)
  try { await fetch(D.endpoint, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ ref: REF, via, source, text, click: CLICK, page: location.href, ts: new Date().toISOString() }), keepalive: true }); } catch (_) {}
}
const form = $('#lead');
if (form) {
  const fPhone = $('#fPhone'), fErr = $('#fPhoneErr');
  const compose = () => {
    const v = id => ($(id) || { value: '' }).value.trim();
    return [`Hola, soy ${v('#fName') || '(sin nombre)'}.`, `Negocio: ${v('#fBiz')}.`, v('#fCity') && `Ciudad: ${v('#fCity')}.`,
      v('#fMsg') && `Necesito: ${v('#fMsg')}`, `Teléfono: ${v('#fPhone')}.`, 'Quiero presupuesto.', `Ref: ${REF}`].filter(Boolean).join('\n');
  };
  const valid = () => {
    fPhone.removeAttribute('aria-invalid'); fErr.textContent = '';
    if (fPhone.value.replace(/\D/g, '').length < 9) { fPhone.setAttribute('aria-invalid', 'true'); fErr.textContent = 'Escribe un teléfono de al menos 9 cifras.'; fPhone.focus(); return false; }
    return true;
  };
  form.addEventListener('submit', e => { e.preventDefault(); if (!valid()) return; postLead('whatsapp', compose(), 'form'); track('generate_lead', { method: 'form_whatsapp', lead_id: REF }); window.open(WA(compose()), '_blank', 'noopener'); });
  $('#sendMail').addEventListener('click', () => { if (!valid()) return; postLead('email', compose(), 'form'); track('generate_lead', { method: 'form_email', lead_id: REF });
    location.href = `mailto:${D.email}?subject=${encodeURIComponent('Presupuesto LamaLux')}&body=${encodeURIComponent(compose())}`; });
  document.addEventListener('click', e => { const a = e.target.closest('[data-msg]:not([data-quiz])'); if (!a) return; $('#fMsg').value = a.dataset.msg; if (a.dataset.biz) $('#fBiz').value = a.dataset.biz; });
}

/* ---------- quiz: 3 clics + teléfono. Lo abren todos los botones con data-quiz ---------- */
const quiz = $('#quiz'), qSteps = $$('.q-step', quiz), qa = {}; let qi = 0, qCtx = {};
const MODEL = {}; D.cats.forEach(c => c.models.forEach(m => { MODEL[m.model] = { cat: c, m }; }));
const PLAN = D.plans; // equipos orientativos de partida, ver src/build_site.py (PLANS); revisar con ventas
const kind = n => /Hostel|Residencia/.test(n) ? 'alojamiento' : /Hotel/.test(n) ? 'hotel' : /Tintorer/.test(n) ? 'tintoreria' : 'autoservicio';
function plan() {
  if (qCtx.equip) return qCtx.equip;
  const local = qa.local === 'Aún no tengo local' || !qa.local ? 'De 40 a 80 m²' : qa.local;
  return PLAN[kind(qa.negocio || '')][local];
}
function showQ(i) {
  qi = i;
  qSteps.forEach((s, k) => s.classList.toggle('on', k === i));
  $('#qBar').style.width = (Math.min(i + 1, 4) / 4 * 100) + '%';
  $('#qCount').textContent = i < 4 ? `Paso ${i + 1} de 4` : 'Solicitud lista';
  $('#qBack').hidden = i === 0 || i >= 4;
  if (i === 3) renderRec();
  const first = qSteps[i].querySelector(i === 3 ? '#qName' : 'button[aria-pressed=true], button');
  if (first) setTimeout(() => first.focus({ preventScroll: true }), RM ? 0 : 60);
}
function renderRec() {
  const p = plan(), noLocal = qa.local === 'Aún no tengo local';
  const loc = qCtx.skipLocal ? '' : ` ${noLocal || !qa.local ? 'Aún sin local.' : 'Local ' + String(qa.local).toLowerCase() + '.'}`;
  const one = qCtx.equip && qCtx.equip.length === 1 && qCtx.equip[0][0] === 1 ? `Te interesa el ${qCtx.equip[0][1]}.` : '';
  $('#qFor').textContent = qCtx.equip ? `${qCtx.note || one || 'Según tu cálculo.'}${loc}`
    : `Para ${String(qa.negocio || 'tu negocio').toLowerCase()}${noLocal ? ', en un local tipo de 40 a 80 m²' : ', ' + String(qa.local).toLowerCase()}${qCtx.model ? '. Te interesa el ' + qCtx.model : ''}.`;
  $('#qRec').innerHTML = p.map(([n, id]) => {
    const { cat: c, m } = MODEL[id], img = c.front.replace('.webp', '-xs.webp');
    const pics = Array.from({ length: Math.min(n, 4) }, () => `<img src="${img}" alt="">`).join('');
    return `<li><span class="pics">${pics}</span><span><b>${n} × ${c.single.toLowerCase()} ${m.load}</b><small>${id}</small></span></li>`;
  }).join('');
}
function quizText() {
  const via = ($('input[name=qVia]:checked', quiz) || {}).value || 'WhatsApp';
  const eq = plan().map(([n, id]) => `${n} × ${id}`).join(', ');
  return [`Hola, soy ${$('#qName').value.trim() || '(sin nombre)'}.`, `Negocio: ${qa.negocio || '-'}.`, `Local: ${qa.local || '-'}.`, `Empezar: ${qa.plazo || '-'}.`,
    qCtx.msg && qCtx.msg, `Equipo orientativo: ${eq}.`, `Teléfono: ${$('#qPhone').value.trim()}.`, D.city ? `Ciudad: ${D.city}.` : '',
    via === 'WhatsApp' ? 'Quiero el precio por WhatsApp.' : via === 'Llamada' ? 'Prefiero que me llaméis.' : 'Prefiero recibir el precio por email.', `Ref: ${REF}`].filter(Boolean).join('\n');
}
function openQuiz(el) {
  let equip = null; try { equip = el.dataset.equip ? JSON.parse(el.dataset.equip) : null; } catch (_) {}
  qCtx = { msg: el.dataset.msg || '', equip, model: equip ? '' : (el.dataset.msg || '').match(/LX\d+-[A-Z]+/)?.[0] || '',
    note: el.dataset.for || '', skipLocal: (el.dataset.skip || '').includes('local') };
  const biz = el.dataset.quiz || el.dataset.biz || '';
  $$('.opts button', quiz).forEach(b => b.setAttribute('aria-pressed', 'false'));
  ['negocio', 'local', 'plazo'].forEach(k => delete qa[k]);
  let start = 0;
  if (biz) {
    const b = $$('[data-q=negocio] .opts button', quiz).find(x => x.textContent.startsWith(biz.split(' ')[0]));
    if (b) { qa.negocio = b.textContent; b.setAttribute('aria-pressed', 'true'); }
    else qa.negocio = biz; // sector sin botón propio (gimnasio, peluquería...): ya sabemos el negocio
    start = qCtx.skipLocal ? 2 : 1;
  }
  if (typeof quiz.showModal === 'function') quiz.showModal(); else quiz.setAttribute('open', '');
  showQ(start);
  track('quiz_open', { label: biz || 'general' });
}
document.addEventListener('click', e => { const a = e.target.closest('[data-quiz]'); if (!a) return; e.preventDefault(); openQuiz(a); });
qSteps.forEach((s, k) => $$('.opts button', s).forEach(b => b.addEventListener('click', () => {
  qa[s.dataset.q] = b.textContent;
  $$('.opts button', s).forEach(x => x.setAttribute('aria-pressed', x === b));
  track('quiz_step', { label: s.dataset.q + ': ' + b.textContent });
  setTimeout(() => showQ(k + 1 === 1 && qCtx.skipLocal ? 2 : k + 1), RM ? 0 : 180);
})));
$('#qBack').addEventListener('click', () => showQ(Math.max(0, qi - 1 === 1 && qCtx.skipLocal ? 0 : qi - 1)));
$('#qClose').addEventListener('click', () => quiz.close());
quiz.addEventListener('click', e => { if (e.target === quiz) quiz.close(); }); // clic fuera
$('#quizForm').addEventListener('submit', e => {
  e.preventDefault();
  const ph = $('#qPhone'), er = $('#qErr'); ph.removeAttribute('aria-invalid'); er.textContent = '';
  if (ph.value.replace(/\D/g, '').length < 9) { ph.setAttribute('aria-invalid', 'true'); er.textContent = 'Escribe un teléfono de al menos 9 cifras.'; ph.focus(); return; }
  const via = ($('input[name=qVia]:checked', quiz) || {}).value || 'WhatsApp', text = quizText(), name = $('#qName').value.trim();
  postLead(via.toLowerCase(), text, 'quiz'); track('generate_lead', { method: 'quiz_' + via.toLowerCase(), lead_id: REF });
  $('#qDone').textContent = name ? `Listo, ${name}.` : 'Listo.';
  if (via === 'Email') {
    $('#qDoneTxt').textContent = 'Hemos abierto tu correo con la solicitud. Envíala y te respondemos con el precio.';
    location.href = `mailto:${D.email}?subject=${encodeURIComponent('Presupuesto LamaLux')}&body=${encodeURIComponent(text)}`;
  } else {
    $('#qDoneTxt').textContent = via === 'Llamada' ? 'Hemos abierto WhatsApp con tu solicitud y tu teléfono. Envíala y te llamamos.' : 'Hemos abierto WhatsApp con tu solicitud. Envíala y te respondemos con el precio.';
    window.open(WA(text), '_blank', 'noopener');
  }
  $('#qWa').href = WA(text);
  showQ(4);
});

/* ---------- botón flotante de WhatsApp con temas ---------- */
const fab = $('#fab'), chatP = $('#chatPanel'), chat = $('#chat');
const setChat = o => { chatP.hidden = !o; fab.setAttribute('aria-expanded', o); };
fab.addEventListener('click', () => setChat(chatP.hidden));
document.addEventListener('click', e => { if (!chat.contains(e.target)) setChat(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') setChat(false); });
{ // кнопка WhatsApp прячется над блоком контактов и над подвалом, чтобы не закрывать текст
  const vis = new Map();
  const io = new IntersectionObserver(es => { es.forEach(en => vis.set(en.target, en.isIntersecting)); chat.classList.toggle('hide', [...vis.values()].some(Boolean)); }, { threshold: .05 });
  [$('#contacto'), $('.ftr')].filter(Boolean).forEach(el => io.observe(el));
}

/* ---------- contador de ciclos y ojo de buey que gira con el scroll ---------- */
$$('.count').forEach(el => {
  if (RM) return;
  const to = +el.dataset.to; el.textContent = '0';
  new IntersectionObserver(([en], io) => {
    if (!en.isIntersecting) return; io.disconnect();
    const t0 = performance.now(), d = 1600;
    const step = t => { const k = Math.min(1, (t - t0) / d), e = 1 - Math.pow(1 - k, 3); el.textContent = fmt(to * e); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  }, { threshold: .2 }).observe(el);
});
const port = $('.porthole video');
if (port && !RM) {
  let tick = false;
  addEventListener('scroll', () => { if (tick) return; tick = true; requestAnimationFrame(() => {
    tick = false; const r = port.parentElement.getBoundingClientRect(); const p = (innerHeight - r.top) / (innerHeight + r.height);
    if (p > 0 && p < 1) port.style.transform = `scale(1.55) rotate(${(p * 120 - 60).toFixed(1)}deg)`;
  }); }, { passive: true });
}

/* ---------- ventas: tarjeta «¿Te ayudamos a elegir?» (todas las pantallas) y aviso al salir (escritorio).
   Como mucho una vez cada 2-3 días, nunca si ya abrió el cuestionario, escribió o llamó. ---------- */
const nudge = $('#nudge'), exitD = $('#exitDlg');
if (nudge && exitD && quiz) {
  const stamp = k => { try { return +localStorage.getItem(k) || 0; } catch (_) { return 0; } };
  const mark = k => { try { localStorage.setItem(k, String(Date.now())); } catch (_) {} };
  const recent = (k, days) => Date.now() - stamp(k) < days * 864e5;
  let engaged = false, shown = false;
  document.addEventListener('click', e => {
    if (e.target.closest('[data-quiz],a[href*="wa.me"],a[href^="tel:"],a[href^="mailto:"]')) { engaged = true; nudge.hidden = true; }
  }, true);
  const pageCta = () => $('main .btn-primary[data-quiz]') || $('main [data-quiz]');
  const go = el => openQuiz(pageCta() || el);
  $('#nudgeGo').addEventListener('click', e => { mark('lmx_nudge'); nudge.hidden = true; engaged = true; go(e.currentTarget); });
  $('.nudge-x', nudge).addEventListener('click', () => { mark('lmx_nudge'); nudge.hidden = true; track('nudge_close'); });
  const showNudge = () => {
    if (shown || engaged || recent('lmx_nudge', 2) || quiz.open || exitD.open) return;
    shown = true; nudge.hidden = false; track('nudge_show');
  };
  if (!recent('lmx_nudge', 2)) {
    setTimeout(showNudge, 40000);
    const onScroll = () => {
      const h = document.documentElement;
      if (scrollY / Math.max(1, h.scrollHeight - innerHeight) > .55) { removeEventListener('scroll', onScroll); showNudge(); }
    };
    addEventListener('scroll', onScroll, { passive: true });
  }
  if (matchMedia('(hover:hover) and (pointer:fine) and (min-width:901px)').matches && typeof exitD.showModal === 'function') {
    const t0 = Date.now();
    document.addEventListener('mouseout', e => {
      if (e.relatedTarget || e.clientY > 8 || engaged || Date.now() - t0 < 12000 || recent('lmx_exit', 3) || quiz.open || exitD.open) return;
      mark('lmx_exit'); nudge.hidden = true; exitD.showModal(); track('exit_show');
    });
    $('#exitGo').addEventListener('click', e => { exitD.close(); engaged = true; go(e.currentTarget); });
    $('.exitd-x', exitD).addEventListener('click', () => exitD.close());
    exitD.addEventListener('click', e => { if (e.target === exitD) exitD.close(); });
  }
}

/* ---------- aviso de cookies (solo si hay GTM_ID en CONFIG): Aceptar, Rechazar y Configurar con el mismo peso ---------- */
const ckb = $('#ckb');
if (ckb) {
  const save = (analytics, ads) => {
    const c = { analytics, ads, ts: Date.now() };
    try { localStorage.setItem('lmx_consent', JSON.stringify(c)); } catch (_) {}
    window.lmxConsent = c;
    const g = v => v ? 'granted' : 'denied';
    if (typeof window.gtag === 'function') window.gtag('consent', 'update', { analytics_storage: g(analytics), ad_storage: g(ads), ad_user_data: g(ads), ad_personalization: g(ads) });
    ckb.hidden = true; track('consent_update', { analytics, ads });
  };
  let stored = null; try { stored = JSON.parse(localStorage.getItem('lmx_consent')); } catch (_) {}
  if (!stored) ckb.hidden = false;
  $('#ckbYes').addEventListener('click', () => {
    const opts = !$('#ckbOpts').hidden;
    save(opts ? $('#ckbA').checked : true, opts ? $('#ckbP').checked : true);
  });
  $('#ckbNo').addEventListener('click', () => save(false, false));
  $('#ckbCfg').addEventListener('click', () => { $('#ckbOpts').hidden = false; $('#ckbYes').textContent = 'Guardar'; });
  const open = $('#ckbOpen');
  if (open) open.addEventListener('click', e => { e.preventDefault(); ckb.hidden = false; });
}
})();
