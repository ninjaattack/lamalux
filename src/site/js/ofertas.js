// расчёт стены: сколько колонн встаёт против стиральной и сушильной по отдельности (ширины из specs.py)
// слова для подписей лежат в data-t-* блока, чтобы языковые версии (tools/i18n.py) их переводили
(() => {
  const box = document.getElementById('ofCalc');
  if (!box) return;
  const cols = JSON.parse(box.dataset.cols), $ = id => document.getElementById(id), t = box.dataset;
  const wall = $('ofWall'), kg = $('ofKg');
  const plural = (n, a, b) => n + ' ' + (n === 1 ? a : b);
  const pair = n => plural(n, t.tLav, t.tLavs) + ' ' + t.tY + ' ' + plural(n, t.tSec, t.tSecs);
  const draw = () => {
    const m = +wall.value, c = cols[+kg.value], mm = m * 1000;
    const nc = Math.floor(mm / c.col), ns = Math.floor(mm / c.sep);
    $('ofWallOut').textContent = String(m).replace('.', ',') + ' m';
    $('ofCol').textContent = nc * 2;
    $('ofColS').textContent = plural(nc, t.tCol, t.tCols) + ': ' + pair(nc);
    $('ofSep').textContent = ns * 2;
    $('ofSepS').textContent = pair(ns);
  };
  wall.addEventListener('input', draw); kg.addEventListener('change', draw); draw();
})();
