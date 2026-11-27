/* Guías: progreso de lectura, índice con scrollspy, mini herramientas y buscador del hub. Sin librerías. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const RMo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // números como en la ficha: 2,2 · 10,5 · 1675 · 35.000
  const nf = (v, d = 0) => { const s = Number(v).toFixed(d).replace('.', ','); const [a, b] = s.split(','); const i = Math.abs(+a) >= 10000 ? a.replace(/\B(?=(\d{3})+(?!\d))/g, '.') : a; return b ? i + ',' + b : i; };
  const eur = v => (v >= 100 ? nf(Math.round(v)) : nf(v, 2)) + ' €';
  const P = (window.LMX_PAGE || {}).gd || {};

  /* ---------- artículo: progreso + índice ---------- */
  const art = $('.gd-article'), bar = $('.gd-progress i'), toc = $('.gd-toc');
  if (art && bar) {
    let tick = false;
    const upd = () => {
      tick = false;
      const r = art.getBoundingClientRect(), h = r.height - innerHeight * .6;
      bar.style.setProperty('--p', Math.max(0, Math.min(1, -r.top / Math.max(h, 1))).toFixed(4));
    };
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
    upd();
  }
  if (toc) {
    toc.classList.add('gd-js');
    const btn = $('.gd-toc-b', toc), cur = $('.gd-toc-cur', toc), links = $$('ol a', toc);
    const secs = links.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
    btn.addEventListener('click', () => { const o = toc.classList.toggle('open'); btn.setAttribute('aria-expanded', o); });
    links.forEach(a => a.addEventListener('click', () => { toc.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }));
    const mark = id => links.forEach(a => {
      const on = a.hash === '#' + id;
      if (on) { a.setAttribute('aria-current', 'true'); cur.textContent = a.textContent; } else a.removeAttribute('aria-current');
    });
    const spy = () => {
      let id = secs[0] && secs[0].id;
      for (const s of secs) if (s.getBoundingClientRect().top < innerHeight * .3) id = s.id;
      mark(id);
    };
    let t = false;
    addEventListener('scroll', () => { if (!t) { t = true; requestAnimationFrame(() => { t = false; spy(); }); } }, { passive: true });
    spy();
  }

  /* ---------- herramientas ---------- */
  // range + number enlazados; cualquier cambio recalcula
  const link = (el, run) => {
    $$('input[type=number][data-for]', el).forEach(n => {
      const r = document.getElementById(n.dataset.for);
      r.addEventListener('input', () => { n.value = r.value; run(); });
      n.addEventListener('input', () => { if (n.value !== '') { r.value = n.value; run(); } });
    });
    $$('select, input[type=radio], .gd-cnt input', el).forEach(i => i.addEventListener('input', run));
  };
  const val = id => { const n = $(`[data-for="${id}"]`); const v = parseFloat(n ? n.value : document.getElementById(id).value); return isNaN(v) ? 0 : v; };
  const out = (el, k, v) => { const o = $(`[data-o="${k}"]`, el); if (o) o.textContent = v; };
  const press = (btns, b) => btns.forEach(x => x.setAttribute('aria-pressed', x === b));
  const setv = (id, v) => { document.getElementById(id).value = v; const n = $(`[data-for="${id}"]`); if (n) n.value = v; };

  const T = {
    gcalc(el) {
      const chips = $$('.gd-chip', el); let ficha = 363;
      const run = () => {
        const d = val('gcD'), r = val('gcR'), g = Math.pow(2 * Math.PI * r / 60, 2) * (d / 2000) / 9.81;
        out(el, 'g', nf(Math.round(g)));
        const ch = chips.find(c => +c.dataset.d === d && +c.dataset.r === r);
        press(chips, ch || null);
        out(el, 'ficha', ch ? `Cálculo con el diámetro del tambor. El fabricante declara ${ch.dataset.g} para este modelo.` : 'Aproximación para tus datos.');
      };
      chips.forEach(c => c.addEventListener('click', () => { setv('gcD', c.dataset.d); setv('gcR', c.dataset.r); ficha = c.dataset.g; run(); }));
      link(el, run); run();
    },
    fit(el) {
      const fig = $('.gd-stack');
      const run = () => {
        const door = val('ftDoor'), hh = val('ftH'); let n = 0;
        $$('li[data-w]', el).forEach(li => { const ok = +li.dataset.w < door && +li.dataset.h < hh; li.className = ok ? 'ok' : 'no'; n += ok; });
        out(el, 'n', n);
        if (fig) {
          const c = $('.ceil', fig), k = +c.dataset.k, f = +c.dataset.floor, y = Math.max(8, f - hh * k);
          $('path', c).setAttribute('d', `M10 ${y.toFixed(1)}H550`); const t = $('text', c); t.setAttribute('y', (y - 8).toFixed(1));
          $('.ceil-v', c).textContent = nf(hh);
          $$('.mach', fig).forEach(m => m.classList.toggle('over', +m.dataset.h >= hh));
        }
      };
      link(el, run); run();
    },
    kw(el) {
      const run = () => {
        const m = P.m[$('#kwM').value], h = val('kwH'), p = val('kwP'), kwh = m.heat * h, day = kwh * p;
        out(el, 'kw', nf(m.heat, m.heat % 1 ? 1 : 0) + ' kW'); out(el, 'kwh', nf(kwh, kwh % 1 ? 1 : 0) + ' kWh al día');
        out(el, 'day', eur(day)); out(el, 'month', eur(day * 30));
      };
      link(el, run); run();
    },
    power(el) {
      const chips = $$('.gd-chip', el), ins = $$('.gd-cnt input', el);
      const run = () => {
        const gas = ($('input[name=pwHeat]:checked', el) || {}).value === 'g'; let w = 0, d = 0;
        ins.forEach(i => {
          const n = Math.max(0, parseInt(i.value, 10) || 0), m = P.m[i.dataset.m];
          if (m.c === 'w') w += n * (m.heat + m.motor);
          else if (m.c === 'wd') { w += n * (m.heat + m.motor); d += n * ((gas ? 0 : m.dheat) + m.dmotor + m.dfan); }
          else { const k = m.c === 'dd' ? 2 : 1; d += n * k * ((gas ? 0 : m.heat) + m.motor + m.fan); }
        });
        out(el, 'w', nf(w, 1) + ' kW'); out(el, 'd', nf(d, 1) + ' kW'); out(el, 'tot', nf(w + d, 1) + ' kW');
        const key = chips.find(c => { const pl = P.plans.autoservicio[c.dataset.plan]; return ins.every(i => (pl.find(x => x[1] === i.dataset.m) || [0])[0] === (parseInt(i.value, 10) || 0)); });
        press(chips, key || null);
      };
      chips.forEach(c => c.addEventListener('click', () => {
        const pl = P.plans.autoservicio[c.dataset.plan];
        ins.forEach(i => { i.value = (pl.find(x => x[1] === i.dataset.m) || [0])[0]; }); run();
      }));
      link(el, run); run();
    },
    rev(el) {
      const run = () => {
        const v = val('rvW') * val('rvU') * 30 * (val('rvP') + val('rvD') / 100 * val('rvS'));
        out(el, 'm', nf(Math.round(v / 10) * 10) + ' €');
      };
      link(el, run); run();
    },
    plans(el) {
      const kc = $$('[data-k]', el), sc = $$('[data-s]', el), names = { w: 'lavadora', ds: 'secadora', dd: 'secadora doble', wd: 'columna' };
      let k = (kc.find(b => b.getAttribute('aria-pressed') === 'true') || kc[0]).dataset.k, s = (sc.find(b => b.getAttribute('aria-pressed') === 'true') || sc[0]).dataset.s;
      const cta = $('.gd-cta [data-quiz]'), biz = { autoservicio: 'Lavandería autoservicio', alojamiento: 'Hostel o apartahotel', hotel: 'Hotel o restaurante', tintoreria: 'Tintorería' };
      const run = () => {
        const pl = P.plans[k][s], L = $('[data-o="list"]', el);
        L.innerHTML = pl.map(([n, id]) => { const m = P.m[id], img = `/assets/img/m/${m.c}_front-xs.webp`;
          return `<li><img src="${img}" alt="" width="32" height="50"><b>${n} ×</b><span>${names[m.c]} ${m.load}<small>${id}</small></span></li>`; }).join('');
        const nw = pl.reduce((a, [n, id]) => a + (P.m[id].c === 'w' || P.m[id].c === 'wd' ? n : 0), 0);
        const nd = pl.reduce((a, [n, id]) => a + (P.m[id].c === 'dd' ? 2 * n : P.m[id].c === 'ds' || P.m[id].c === 'wd' ? n : 0), 0);
        out(el, 'sum', `${nw} puestos de lavado y ${nd} tambores de secado.`);
        press(kc, kc.find(b => b.dataset.k === k)); press(sc, sc.find(b => b.dataset.s === s));
        if (cta) { cta.dataset.equip = JSON.stringify(pl); cta.dataset.quiz = biz[k]; cta.dataset.biz = biz[k]; }
      };
      kc.forEach(b => b.addEventListener('click', () => { k = b.dataset.k; run(); }));
      sc.forEach(b => b.addEventListener('click', () => { s = b.dataset.s; run(); }));
      run();
    },
    gasdec(el) {
      const run = () => {
        const a = n => ($(`input[name=${n}]:checked`, el) || {}).value, gas = a('gq1'), pw = a('gq2'), st = a('gq3');
        let r = 'Responde las preguntas', why = 'Te diremos qué versión mirar primero. La decisión final depende de tus tarifas.';
        if (st === '1') { r = 'Mira la versión de vapor'; why = 'Si el edificio ya produce vapor, la secadora puede usarlo y no necesita gas ni tanta potencia eléctrica.'; }
        else if (gas === '1' && pw !== '1') { r = 'Mira la versión de gas'; why = 'Pide poca potencia eléctrica. Necesita entrada de gas de 1/2" e instalador habilitado.'; }
        else if (gas === '0' && pw === '1') { r = 'Mira la versión eléctrica'; why = 'Solo necesita luz y salida de aire, pero pide de 10,5 a 25,2 kW por tambor según el modelo.'; }
        else if (gas === '1' && pw === '1') { r = 'Compara gas y eléctrica'; why = 'Las dos encajan en tu local. Decide con tus precios de gas y de luz.'; }
        else if (gas === '0' && pw === '0') { r = 'Consúltanos tu caso'; why = 'Sin gas ni potencia suficiente hay que ver opciones: ampliar potencia, llevar gas o vapor.'; }
        out(el, 'r', r); out(el, 'why', why);
      };
      link(el, run); run();
    },
    wall(el) {
      const run = () => {
        const id = $('#wlM').value, m = P.m[id], L = val('wlL'), g = val('wlG'), n = Math.max(0, Math.floor((L + g) / (m.w + g)));
        out(el, 'n', n); out(el, 's', `${id} de ${nf(m.w)} mm de ancho y ${nf(m.d)} mm de fondo`);
      };
      link(el, run); run();
    }
  };
  $$('[data-gd-tool]').forEach(el => { const f = T[el.dataset.gdTool]; if (f && (P.m || el.dataset.gdTool === 'gcalc' || el.dataset.gdTool === 'rev')) try { f(el); } catch (e) { console.warn('gd tool', e); } });

  /* ---------- hub: buscador y temas ---------- */
  const hub = $('#gdHub');
  if (hub) {
    const q = $('#gdQ'), chips = $$('.gd-hchip', hub), grps = $$('.gd-grp', hub), items = $$('.gd-ix li', hub), cnt = $('.gd-count', hub),
      empty = $('.gd-empty', hub), feat = $('.gd-feat', hub);
    const norm = s => s.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase();
    let cat = '';
    const run = () => {
      const words = norm(q.value.trim()).split(/\s+/).filter(Boolean); let n = 0;
      items.forEach(li => { const ok = (!cat || li.closest('.gd-grp').dataset.c === cat) && words.every(w => li.dataset.q.includes(w)); li.hidden = !ok; n += ok; });
      grps.forEach(g => { g.hidden = !$$('li:not([hidden])', g).length; });
      const filt = words.length || cat;
      feat.hidden = !!filt; empty.hidden = n > 0;
      cnt.textContent = filt ? (n === 1 ? '1 guía' : `${n} guías`) + (words.length ? ` para «${q.value.trim()}»` : '') : '';
      press(chips, chips.find(c => c.dataset.c === cat));
    };
    chips.forEach(c => c.addEventListener('click', () => {
      cat = c.dataset.c; run(); history.replaceState(null, '', cat ? '#' + cat : location.pathname);
      const top = $('.gd-hchips', hub).getBoundingClientRect().bottom + scrollY - 76;
      if (scrollY > top) scrollTo({ top: top - 60, behavior: RMo ? 'auto' : 'smooth' });
    }));
    q.addEventListener('input', run);
    const h = location.hash.slice(1); if (h && grps.some(g => g.dataset.c === h)) { cat = h; }
    run();
  }
})();
