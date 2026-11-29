// Админка машины продаж LamaLux. Без библиотек. Данные только с этого компьютера (/api/...).
(function () {
  'use strict';
  var view = document.getElementById('view'), card = document.getElementById('card'), shade = document.getElementById('shade');
  var COLORS = { queued: 'var(--pz-blue)', sent: 'var(--pz-blue)', opened: 'var(--pz-yellow)', replied: 'var(--pz-green)', talk: 'var(--pz-green)', call: 'var(--pz-red)', won: 'var(--pz-green)', stop: 'var(--ink)', lost: 'var(--ink)' };
  var MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
  var poll;
  var baseState = { q: '', status: '', channel: '', offer: '', page: 0 }, sumBy = 'offer';

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function get(url) { return fetch(url).then(function (r) { return r.json(); }); }
  function post(url, data) { return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-Machine': '1' }, body: JSON.stringify(data || {}) }).then(function (r) { return r.json(); }); }
  function dayRu(iso) { var d = iso.split('-'); return +d[2] + ' ' + MONTHS[+d[1] - 1]; }
  function when(ts) { if (!ts) return ''; var d = ts.slice(0, 10).split('-'); return +d[2] + ' ' + MONTHS[+d[1] - 1].slice(0, 3) + (ts.length > 11 && ts.slice(11, 16) !== '00:00' ? ', ' + ts.slice(11, 16) : ''); }
  function num(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  function place(l) { return [l.city, l.province !== l.city ? l.province : ''].filter(Boolean).join(' · '); }

  function row(l, sub, right) {
    return '<button class="row" data-id="' + esc(l.id) + '"><span class="dot" style="--c:' + (COLORS[l.status] || 'var(--card-2)') + '"></span>' +
      '<span class="row-t"><b>' + esc(l.name) + '</b><small>' + esc(sub) + '</small></span>' + (right || '') + '</button>';
  }

  // ───────── Сегодня
  function today() {
    get('/api/today').then(function (d) {
      var s = d.stats, h = '', lim = window.matchMedia('(max-width:760px)').matches ? 6 : 12;
      h += '<div class="top"><div><p class="eyebrow">Сегодня</p><h1>' + dayRu(d.day) + '</h1></div>' + (s.demo ? '<span class="pill demo">Пример, цифры условные</span>' : '') + '<span class="sp"></span>' +
        chanPill(d.channels.wa) + chanPill(d.channels.email) + '</div>';
      h += alerts(d.channels);
      if (d.test.running || d.test.sent) h += '<div class="alert soft test"><span class="pulse' + (d.test.running ? ' on' : '') + '"></span>' + (d.test.running ? 'Тест идёт' : 'Тест прошёл') + ': отправлено ' + d.test.sent + ' из ' + d.test.total + ', открыли ' + d.test.opened + ', ответили ' + d.test.replied + '. Никому не уходит.</div>';
      else if (d.test.mode) h += '<div class="alert soft">Тестовые контакты включены: всё уходит на ваш номер и вашу почту.</div>';
      clearTimeout(poll);
      if (d.test.running) poll = setTimeout(function () { if ((location.hash || '#today') === '#today') today(); }, 900);
      h += '<div class="tiles">' +
        '<div class="tile lead"><i style="--c:var(--pz-blue)"></i><b>' + s.ready + '</b><span>Написать сегодня</span></div>' +
        '<div class="tile"><i style="--c:var(--pz-yellow)"></i><b>' + s.opened + '</b><span>Открыли страницу</span></div>' +
        '<div class="tile"><i style="--c:var(--pz-green)"></i><b>' + s.replied + '</b><span>Ответили</span></div>' +
        '<div class="tile"><i style="--c:var(--pz-red)"></i><b>' + s.calls + '</b><span>Позвонить</span></div></div>';
      h += '<div class="cols"><section class="box"><div class="box-h"><h2>Тёплые</h2><span class="n">' + d.warm_total + '</span></div><div class="rows">';
      h += d.warm.length ? d.warm.slice(0, lim).map(function (l) { return row(l, (l.fact || l.status_ru) + ' · ' + when(l.ts), '<span class="chip">' + esc(l.status_ru) + '</span>'); }).join('') : '<p class="empty">Пока никто не открыл страницу.</p>';
      h += '</div></section><section class="box"><div class="box-h"><h2>Очередь</h2><span class="n">' + d.queue.length + '</span><span class="sp"></span>' + (d.queue.length ? '<a class="btn primary sm" href="#send">Начать отправку</a>' : '') + '</div><div class="rows">';
      h += d.queue.length ? d.queue.slice(0, lim).map(function (l) { return row(l, place(l) + ' · ' + l.offer_ru, '<span class="chip ' + l.channel + '">' + esc(l.channel_ru) + '</span>'); }).join('') :
        '<p class="empty">Очередь пуста.</p><button class="btn primary" id="build">Собрать на сегодня</button>';
      if (d.queue.length > lim) h += '<a class="more" href="#base">Ещё ' + (d.queue.length - lim) + ' в очереди</a>';
      h += '</div></section></div>';
      h += '<p class="note">В машине ' + num(d.totals.points) + ' прачечных. Владельцев, которым можно написать: ' + num(d.totals.owners) + ', ещё не писали: ' + num(d.totals.left) + '. Подпись в сообщениях: ' + esc(d.settings.firmante) + '.</p>';
      view.innerHTML = h;
      var b = document.getElementById('build');
      if (b) b.onclick = function () { b.disabled = true; post('/api/build').then(today); };
    });
  }

  function chanPill(c) {
    var st = c.health.status === 'pause' ? 'pause' : (c.health.status === 'warn' ? 'warn' : '');
    return '<a class="pill ' + st + '" href="#channels">' + esc(c.name) + ' · ' + c.sent + ' из ' + c.cap + '</a>';
  }
  function alerts(ch) {
    var h = '';
    ['wa', 'email'].forEach(function (k) {
      var c = ch[k];
      if (c.health.status === 'pause') h += '<div class="alert">' + esc(c.name) + ' на паузе: ' + esc(c.health.why) + '. Проверьте тексты и базу.<a class="btn sm" href="#channels">Открыть</a></div>';
      else if (c.health.status === 'warn') h += '<div class="alert soft">' + esc(c.name) + ': отказов стало больше обычного, ' + c.health.neg + ' из ' + c.health.sent + '.</div>';
    });
    return h;
  }

  // ───────── Режим отправки: одна прачечная на экране, одна кнопка
  function send() {
    get('/api/today').then(function (d) {
      var wa = d.channels.wa, list = d.queue.filter(function (q) { return q.channel === 'wa'; }), goal = Math.min(wa.sent + list.length, wa.cap);
      var top = '<div class="send"><div class="top" style="margin-bottom:10px"><div><p class="eyebrow">Отправка · WhatsApp</p><h1>' + wa.sent + ' из ' + goal + '</h1></div><span class="sp"></span><a class="pill" href="#today">Закрыть</a></div>' +
        '<div class="prog"><i style="width:' + (goal ? wa.sent / goal * 100 : 0) + '%"></i></div>';
      if (!wa.ok || !list.length) {
        view.innerHTML = top + '<div class="done"><b>' + (wa.health.status === 'pause' ? 'Пауза' : 'На сегодня всё') + '</b><p>' + esc(wa.why || 'Очередь WhatsApp пуста.') + '</p><a class="btn dark" href="#today">На главный экран</a></div></div>';
        return;
      }
      if (!d.channels.hours) top += '<div class="alert soft">Сейчас в Испании ' + d.channels.now + ', нерабочее время. Лучше писать в будни с 10:00 до 13:30 и с 16:30 до 19:30.</div>';
      get('/api/laundry?id=' + encodeURIComponent(list[0].id)).then(function (l) {
        var m = l.message;
        view.innerHTML = top + '<p class="eyebrow">' + esc(l.offer_ru) + ' · ' + esc(m.lang_ru) + ' · ' + esc(m.variant_ru.toLowerCase()) + '</p><h2>' + esc(l.name) + '</h2><p class="where">' + esc(place(l)) + '</p>' +
          '<div class="msg">' + esc(m.body) + '</div><div class="acts"><a class="btn wa wide" id="go" href="' + esc(m.wa) + '" target="_blank" rel="noopener">Открыть WhatsApp</a>' +
          '<button class="btn dark wide" id="ok" disabled>Отправлено</button><button class="btn" id="skip">Пропустить</button></div>' +
          '<p class="note">Нажмите «Открыть WhatsApp», отправьте сообщение там и вернитесь сюда.</p></div>';
        var ok = document.getElementById('ok');
        document.getElementById('go').onclick = function () { ok.disabled = false; };
        ok.onclick = function () { ok.disabled = true; post('/api/sent', { mid: m.mid }).then(send); };
        document.getElementById('skip').onclick = function () { post('/api/skip', { mid: m.mid }).then(send); };
      });
    });
  }

  // ───────── Каналы: защита номера и ящика
  function channels() {
    get('/api/channels').then(function (d) {
      function box(c, key) {
        var st = { ok: ['ok', 'Всё спокойно'], warn: ['warn', 'Отказов больше обычного'], pause: ['pause', 'Пауза'] }[c.health.status];
        var h = '<section class="box"><div class="box-h"><h2>' + esc(c.name) + '</h2><span class="sp"></span><span class="pill ' + st[0] + '">' + st[1] + '</span></div>' +
          '<div class="big"><b>' + c.sent + '</b><span>из ' + c.cap + ' на сегодня</span></div>' +
          '<div class="steps">' + c.ramp.map(function (n, i) { return '<span class="' + (i + 1 === c.week && !c.manual_cap ? 'on' : '') + '"><small>НЕД ' + (i + 1) + (i === c.ramp.length - 1 ? '+' : '') + '</small>' + n + '</span>'; }).join('') + '</div>' +
          '<div class="lines"><div><span>Как отправляется</span>' + esc(c.mode) + '</div>' +
          '<div><span>Отказы за последние ' + (c.health.sent || 0) + '</span>' + c.health.neg + (c.health.sent ? ' · ' + String(Math.round(c.health.rate * 1000) / 10).replace('.', ',') + '%' : '') + '</div>' +
          '<div><span>В очереди сегодня</span>' + c.ready + '</div>' +
          (c.month_cap ? '<div><span>Новых разговоров за месяц</span>' + c.month_sent + ' из ' + c.month_cap + '</div>' : '') + '</div>';
        h += '<div class="lines"><div><span>Автоотправка</span>' + esc(c.auto.text) + (c.auto.state === 'on' ? ', раз в ' + c.auto.every + ' мин' : '') + '</div></div>';
        h += '<div class="acts"><button class="btn sm' + (c.auto.on ? '' : ' dark') + '" data-set="auto_' + key + '" data-val="' + (c.auto.on ? 0 : 1) + '">' + (c.auto.on ? 'Выключить автоотправку' : 'Включить автоотправку') + '</button>';
        if (key === 'wa' && c.auto.on) h += '<button class="btn sm" data-set="wa_cold" data-val="' + (c.cold ? 0 : 1) + '">' + (c.cold ? 'Запретить писать незнакомым' : 'Разрешить писать незнакомым') + '</button>';
        if (c.health.status === 'pause') h += '<button class="btn dark sm" data-resume="' + key + '">Снять паузу</button>';
        h += '</div>';
        return h + '</section>';
      }
      var h = '<div class="top"><div><p class="eyebrow">Каналы</p><h1>Защита номера и ящика</h1></div><span class="sp"></span><span class="pill">Стоп-лист · ' + d.stoplist + '</span></div>' +
        '<div class="chan">' + box(d.wa, 'wa') + box(d.email, 'email') + '</div>' +
        '<section class="box rules"><div class="box-h"><h2>Тест</h2><span class="sp"></span>' + (d.test.mode ? '<span class="pill warn">Тестовые контакты включены</span>' : '') + '</div>' +
        '<div class="acts" style="margin-top:0"><button class="btn primary sm" id="trun"' + (d.test.can && !d.test.running ? '' : ' disabled') + '>Тестовый прогон</button>' +
        '<button class="btn sm" id="treset"' + (d.test.can && !d.test.running ? '' : ' disabled') + '>Сбросить тест</button></div>' +
        '<p class="note" style="margin-top:10px">Прогон: машина сама проходит очередь, никому не уходит.</p>' +
        '<div class="filters" style="margin:16px 0 0"><input class="search" id="tphone" placeholder="Ваш номер WhatsApp" value="' + esc(d.settings.test_phone) + '"><input class="search" id="temail" placeholder="Ваша почта" value="' + esc(d.settings.test_email) + '">' +
        '<button class="btn sm' + (d.test.mode ? '' : ' dark') + '" id="tmode">' + (d.test.mode ? 'Выключить тестовые контакты' : 'Слать всё на эти контакты') + '</button></div></section>' +
        '<section class="box rules"><div class="box-h"><h2>Как машина бережёт номер</h2></div><ul>' +
        '<li>В день пишет мало и прибавляет по неделям.</li><li>Одному владельцу одно сообщение, даже если точек несколько.</li>' +
        '<li>Кто попросил не писать, попадает в стоп-лист навсегда.</li><li>Отказов стало много: канал сам встаёт на паузу.</li>' +
        '<li>Пишет только в рабочие часы Испании, в будни.</li>' +
        '<li>Сама шлёт почту через ящик LamaLux. В WhatsApp сама шлёт только через официальный API, иначе отправляет менеджер.</li></ul></section>';
      view.innerHTML = h;
      view.querySelectorAll('[data-resume]').forEach(function (b) { b.onclick = function () { post('/api/resume', { channel: b.dataset.resume }).then(channels); }; });
      document.getElementById('trun').onclick = function () { post('/api/test_run').then(function (r) { if (r.why) window.alert(r.why); location.hash = '#today'; }); };
      document.getElementById('treset').onclick = function () { post('/api/test_reset').then(function (r) { if (r.why) window.alert(r.why); channels(); }); };
      document.getElementById('tmode').onclick = function () {
        post('/api/settings', { test_phone: document.getElementById('tphone').value.trim(), test_email: document.getElementById('temail').value.trim(), test_mode: d.test.mode ? 0 : 1 }).then(channels);
      };
      view.querySelectorAll('[data-set]').forEach(function (b) { b.onclick = function () { var o = {}; o[b.dataset.set] = b.dataset.val; post('/api/settings', o).then(channels); }; });
    });
  }

  // ───────── База
  function base() {
    var q = Object.keys(baseState).map(function (k) { return k + '=' + encodeURIComponent(baseState[k]); }).join('&');
    get('/api/base?' + q).then(function (d) {
      function sel(key, label) {
        return '<select class="pill" data-f="' + key + '"><option value="">' + label + '</option>' + d.facets[key].map(function (f) {
          return '<option value="' + esc(f.k) + '"' + (baseState[key] === f.k ? ' selected' : '') + '>' + esc(f.ru) + ' · ' + num(f.n) + '</option>';
        }).join('') + '</select>';
      }
      var h = '<div class="top"><div><p class="eyebrow">База</p><h1>' + num(d.total) + ' прачечных</h1></div></div>' +
        '<div class="filters"><input class="search" id="q" placeholder="Название, город, телефон" value="' + esc(baseState.q) + '">' + sel('status', 'Статус') + sel('channel', 'Канал') + sel('offer', 'Предложение') + '</div>' +
        '<section class="box"><div class="rows">' + (d.rows.length ? d.rows.map(function (l) { return row(l, place(l) + ' · ' + l.offer_ru, '<span class="chip">' + esc(l.status_ru) + '</span>'); }).join('') : '<p class="empty">Ничего не нашлось.</p>') + '</div>' +
        '<div class="pager"><button class="btn sm" id="prev"' + (d.page ? '' : ' disabled') + '>Назад</button><span class="eyebrow">' + (d.page * 50 + 1) + '–' + Math.min(d.total, d.page * 50 + 50) + '</span><button class="btn sm" id="next"' + ((d.page + 1) * 50 < d.total ? '' : ' disabled') + '>Дальше</button></div></section>';
      view.innerHTML = h;
      var inp = document.getElementById('q'), t;
      inp.oninput = function () { clearTimeout(t); t = setTimeout(function () { baseState.q = inp.value; baseState.page = 0; base(); }, 350); };
      if (baseState.q) { inp.focus(); inp.setSelectionRange(inp.value.length, inp.value.length); }
      view.querySelectorAll('select[data-f]').forEach(function (s) { s.onchange = function () { baseState[s.dataset.f] = s.value; baseState.page = 0; base(); }; });
      document.getElementById('prev').onclick = function () { baseState.page--; base(); };
      document.getElementById('next').onclick = function () { baseState.page++; base(); };
    });
  }

  // ───────── Сводка
  function summary() {
    get('/api/summary').then(function (d) {
      var f = d.funnel, max = Math.max(1, f.sent);
      var steps = [['Написали', f.sent, 'var(--pz-blue)'], ['Открыли', f.opened, 'var(--pz-yellow)'], ['Ответили', f.replied, 'var(--pz-green)'], ['Разговор', f.talk, 'var(--pz-green)'], ['Продажа', f.won, 'var(--ink)']];
      var names = { offer: 'Предложение', variant: 'Вариант текста', lang: 'Язык', province: 'Провинция', channel: 'Канал' };
      var h = '<div class="top"><div><p class="eyebrow">Сводка</p><h1>Что сработало</h1></div>' + (d.demo ? '<span class="pill demo">Пример, цифры условные</span>' : '') + '</div>' +
        '<section class="box"><div class="funnel">' + steps.map(function (s) { return '<div class="fl"><span>' + s[0] + '</span><span class="bar"><i style="--c:' + s[2] + ';width:' + (s[1] / max * 100) + '%"></i></span><b>' + s[1] + '</b></div>'; }).join('') + '</div></section>' +
        '<section class="box" style="margin-top:14px"><div class="tabs">' + Object.keys(names).map(function (k) { return '<button class="pill' + (k === sumBy ? ' on' : '') + '" data-by="' + k + '">' + names[k] + '</button>'; }).join('') + '</div>' +
        '<table class="tbl"><thead><tr><th>' + names[sumBy] + '</th><th>Написали</th><th>Открыли</th><th>Ответили</th></tr></thead><tbody>' +
        (d.by[sumBy].length ? d.by[sumBy].map(function (r) { return '<tr><td>' + esc(r.ru) + '</td><td>' + r.sent + '</td><td>' + r.opened + '</td><td>' + r.replied + '</td></tr>'; }).join('') : '<tr><td colspan="4">Пока ничего не отправляли.</td></tr>') + '</tbody></table></section>';
      view.innerHTML = h;
      view.querySelectorAll('[data-by]').forEach(function (b) { b.onclick = function () { sumBy = b.dataset.by; summary(); }; });
    });
  }

  // ───────── Карточка прачечной
  function openCard(id) {
    get('/api/laundry?id=' + encodeURIComponent(id)).then(function (l) {
      if (l.error) return;
      var m = l.message, h = '<button class="card-x" aria-label="Закрыть"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button>';
      h += '<p class="eyebrow">' + esc(l.segment) + '</p><h2>' + esc(l.name) + '</h2><p class="where">' + esc(place(l)) + (l.points > 1 ? ' · у владельца ' + l.points + ' точек' : '') + '</p>';
      h += '<div class="chips"><span class="chip" style="background:' + (COLORS[l.status] || 'var(--card)') + ';color:' + (COLORS[l.status] && l.status !== 'opened' ? '#fff' : 'var(--ink)') + '">' + esc(l.status_ru) + '</span><span class="chip">' + esc(l.offer_ru) + '</span>' +
        (l.signals.length ? '<span class="chip call">Сигнал: поломка</span>' : '') + (l.rating ? '<span class="chip">★ ' + String(l.rating).replace('.', ',') + ' · ' + l.reviews + '</span>' : '') + '</div>';
      h += '<div class="sec"><div class="sec-h"><span class="eyebrow">' + esc(m.channel_ru) + ' · ' + esc(m.lang_ru) + (m.variant_ru ? ' · ' + esc(m.variant_ru.toLowerCase()) : '') + ' · ' + m.words + ' слов' + (m.draft ? ' · черновик' : '') + '</span></div><div class="msg">' + (m.subject ? '<b>' + esc(m.subject) + '</b>' : '') + esc(m.body) + '</div><div class="acts">';
      if (m.wa && m.status === 'ready') h += '<a class="btn wa sm" href="' + esc(m.wa) + '" target="_blank" rel="noopener">Открыть WhatsApp</a>';
      if (m.status === 'ready') h += '<button class="btn dark sm" data-sent="' + m.mid + '">Отправлено</button>';
      if (m.preview) h += '<a class="btn sm" href="' + esc(m.preview) + '" target="_blank" rel="noopener">Посмотреть письмо</a>';
      if (m.preview && m.status === 'ready') h += '<button class="btn dark sm" data-mail="' + m.mid + '">Отправить письмо</button>';
      h += '<a class="btn sm" href="' + esc(l.page) + '" target="_blank" rel="noopener">Личная страница</a></div></div>';
      if (l.reply) h += '<div class="sec"><div class="sec-h"><span class="eyebrow">Ответить ссылкой</span></div><div class="msg">' + esc(l.reply.body) + '</div><div class="acts"><a class="btn wa sm" href="' + esc(l.reply.wa) + '" target="_blank" rel="noopener">Открыть WhatsApp</a></div></div>';
      h += '<div class="sec"><div class="sec-h"><span class="eyebrow">Отметить</span></div><div class="acts">' +
        '<button class="btn sm" data-mark="reply">Ответил</button><button class="btn sm" data-mark="call_ok">Дозвонились</button><button class="btn sm" data-mark="call_no">Не дозвонились</button>' +
        '<button class="btn sm" data-mark="won">Продажа</button><button class="btn sm" data-mark="stop">Не писать</button></div></div>';
      var kv = [];
      if (l.mobile) kv.push(['Мобильный', esc(l.mobile)]);
      if (l.landline) kv.push(['Городской', esc(l.landline)]);
      if (l.email) kv.push(['Почта', esc(l.email)]);
      if (l.owner) kv.push(['Владелец', esc(l.owner)]);
      if (l.brands) kv.push(['Машины на фото', esc(l.brands)]);
      if (l.website) kv.push(['Сайт', '<a href="' + esc(l.website) + '" target="_blank" rel="noopener">' + esc(l.website.replace(/^https?:\/\/(www\.)?/, '').replace(/\/$/, '')) + '</a>']);
      if (l.gmaps) kv.push(['Карта', '<a href="' + esc(l.gmaps) + '" target="_blank" rel="noopener">Google Maps</a>']);
      kv.push(['От Валенсии', Math.round(l.dist_km) + ' км']);
      if (l.siblings) kv.push(['Тот же номер', 'ещё ' + l.siblings + ' точек']);
      h += '<div class="sec"><div class="sec-h"><span class="eyebrow">Контакты</span></div><dl class="kv">' + kv.map(function (r) { return '<dt>' + r[0] + '</dt><dd>' + r[1] + '</dd>'; }).join('') + '</dl></div>';
      if (l.events.length) h += '<div class="sec"><div class="sec-h"><span class="eyebrow">История</span></div><div class="tl">' + l.events.map(function (e) { return '<div><time>' + when(e.ts) + '</time><span>' + esc(e.ru) + (e.note ? ': ' + esc(e.note) : '') + '</span></div>'; }).join('') + '</div></div>';
      card.innerHTML = h;
      card.classList.add('on'); shade.classList.add('on'); card.setAttribute('aria-hidden', 'false'); card.scrollTop = 0;
      card.querySelector('.card-x').onclick = closeCard;
      card.querySelectorAll('[data-mark]').forEach(function (b) { b.onclick = function () { post('/api/mark', { id: l.id, kind: b.dataset.mark }).then(function () { openCard(l.id); route(true); }); }; });
      var s = card.querySelector('[data-sent]');
      if (s) s.onclick = function () { post('/api/sent', { mid: +s.dataset.sent }).then(function (r) { if (!r.ok && r.why) window.alert(r.why); openCard(l.id); route(true); }); };
      var ml = card.querySelector('[data-mail]');
      if (ml) ml.onclick = function () { ml.disabled = true; post('/api/send_email', { mid: +ml.dataset.mail }).then(function (r) { if (r.why) window.alert(r.why); openCard(l.id); route(true); }); };
    });
  }
  function closeCard() { card.classList.remove('on'); shade.classList.remove('on'); card.setAttribute('aria-hidden', 'true'); }

  function route(keep) {
    var tab = (location.hash || '#today').slice(1).split('/')[0];
    document.querySelectorAll('.nav').forEach(function (a) { a.classList.toggle('on', a.dataset.tab === tab); });
    if (!keep) window.scrollTo(0, 0);
    ({ today: today, base: base, summary: summary, send: send, channels: channels }[tab] || today)();
  }
  view.addEventListener('click', function (e) { var r = e.target.closest('.row[data-id]'); if (r) openCard(r.dataset.id); });
  shade.onclick = closeCard;
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeCard(); });
  window.addEventListener('hashchange', function () { closeCard(); route(); });
  route();
})();
