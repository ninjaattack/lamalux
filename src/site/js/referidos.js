/* programa de referidos: el recomendador recibe un código y un enlace; su contacto nos escribe él mismo (sin datos de terceros) */
(() => {
  const f = document.getElementById('refForm');
  if (!f) return;
  const $id = id => document.getElementById(id);
  const D = Object.assign({}, window.LMX, window.LMX_PAGE);
  const code = phone => { // mismo teléfono = mismo código
    let h = 2166136261; for (const ch of phone.replace(/\D/g, '')) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
    return 'R-' + h.toString(36).toUpperCase().slice(0, 5);
  };
  f.addEventListener('submit', e => {
    e.preventDefault();
    const name = $id('rfName').value.trim(), phone = $id('rfPhone').value.trim(), err = $id('rfErr');
    err.textContent = !name ? 'Escribe tu nombre.' : phone.replace(/\D/g, '').length < 9 ? 'Revisa tu teléfono.'
      : !$id('rfOk').checked ? 'Marca la casilla para continuar.' : '';
    if (err.textContent) return;
    const c = code(phone);
    $id('rfCode').textContent = c;
    $id('rfReg').href = D.wa + encodeURIComponent(`Hola, quiero participar en el programa de referidos LamaLux.\nNombre: ${name}.\nTeléfono: ${phone}.\nMi código: ${c}.`);
    const link = D.wa + encodeURIComponent(`Hola, vengo recomendado por ${name} (código ${c}). Quiero información sobre maquinaria LamaLux.`);
    $id('rfLink').value = link;
    $id('rfOut').hidden = false;
    if (navigator.share) $id('rfShare').hidden = false;
    if (typeof postLead === 'function') postLead('referido', `Programa de referidos: nueva alta.\nNombre: ${name}.\nTeléfono: ${phone}.\nCódigo: ${c}.`, 'referidos');
    (window.dataLayer = window.dataLayer || []).push({ event: 'referral_code' });
  });
  $id('rfCopy').addEventListener('click', async () => {
    const i = $id('rfLink'); i.select();
    try { await navigator.clipboard.writeText(i.value); } catch (_) { document.execCommand && document.execCommand('copy'); }
    $id('rfCopy').textContent = 'Copiado';
  });
  $id('rfShare').addEventListener('click', () => navigator.share({ text: 'Te paso el contacto de LamaLux para tu lavandería:', url: $id('rfLink').value }).catch(() => {}));
})();
