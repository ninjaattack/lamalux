"""Тексты первого сообщения и напоминания. Только факты, которые назвал клиент:
гарантия 3 года (2 полных и третий на запчасти), рассрочка без банка, почти вся линейка на складе,
своя бригада, оклейка в цвет, колонна без анкеров. Цен и сроков поставки нет: клиент их не дал.
Каталанский и галисийский собраны из формулировок перевода сайта; носитель их не читал.
"""
import re
from urllib.parse import quote

# Первое сообщение в двух вариантах, чтобы сравнить делом:
#   q: короткий вопрос без ссылки (ссылку шлём, когда человек ответил);
#   l: одна мысль и ссылка на личную страницу.
# Каждое заканчивается вопросом: на вопрос отвечают, на объявление нет.
WA = {
 "es": {
  "q": {
   "mas": "Hola, soy {f} de LamaLux (Valencia). Tenemos columnas lavadora + secadora que ocupan el hueco de una sola máquina, sin anclajes. ¿Os enseño cómo quedarían en {name}?",
   "renovar": "Hola, soy {f} de LamaLux (Valencia). Vendemos lavadoras y secadoras de autoservicio con pago a plazos sin banco. ¿Tenéis pensado renovar alguna máquina en {name}?",
   "averia": "Hola, soy {f} de LamaLux (Valencia). Tenemos lavadoras y secadoras de autoservicio en almacén y las monta nuestro equipo. ¿Tenéis alguna máquina parada en {name}?",
   "colada": "Hola, soy {f} de LamaLux (Valencia). Cambiamos máquinas sin cambiar el aspecto del local: las vinilamos en vuestro color. ¿Os enseño cómo quedarían en {name}?",
   "red": "Hola, soy {f} de LamaLux (Valencia). Vendemos lavadoras y secadoras de autoservicio con pago a plazos sin banco. ¿Os paso los datos para comparar con las máquinas de vuestra red?",
   "multi": "Hola, soy {f} de LamaLux (Valencia). Llevamos máquinas, montaje y servicio técnico para quien tiene varias lavanderías. ¿Hablo contigo para {name} o con otra persona?",
  },
  "l": {
   "mas": "Hola, soy {f} de LamaLux (Valencia). Con nuestras columnas caben más máquinas en la misma pared. Lo he preparado para {name}: {link} ¿Os encaja?",
   "renovar": "Hola, soy {f} de LamaLux (Valencia). Lavadoras y secadoras de autoservicio con pago a plazos sin banco. Lo he preparado para {name}: {link} ¿Os encaja?",
   "averia": "Hola, soy {f} de LamaLux (Valencia). Tenemos máquinas de autoservicio en almacén y las monta nuestro equipo. Lo he preparado para {name}: {link} ¿Os hace falta alguna?",
   "colada": "Hola, soy {f} de LamaLux (Valencia). Cambiamos máquinas sin cambiar el aspecto del local. Lo he preparado para {name}: {link} ¿Os encaja?",
   "red": "Hola, soy {f} de LamaLux (Valencia). Para comparar con las máquinas de vuestra red: pago a plazos sin banco y montaje con equipo propio. Aquí está: {link} ¿Lo vemos?",
   "multi": "Hola, soy {f} de LamaLux (Valencia). Máquinas, montaje y servicio técnico para varias lavanderías. Lo he preparado para {name}: {link} ¿Hablo contigo o con otra persona?",
  },
  "again": "Hola de nuevo, soy {f} de LamaLux. Os dejo el resumen para {name}, por si os sirve: {link} Si no os interesa, decídmelo y no escribo más.",
  "yes": "Gracias por responder. Aquí lo tenéis, preparado para {name}: {link} ¿Os llamo y lo vemos en cinco minutos?",
 },
 "ca": {
  "q": {
   "mas": "Hola, soc {f} de LamaLux (València). Tenim columnes rentadora + assecadora que ocupen el forat d'una sola màquina, sense ancoratges. Us ensenyo com quedarien a {name}?",
   "renovar": "Hola, soc {f} de LamaLux (València). Venem rentadores i assecadores d'autoservei amb pagament a terminis sense banc. Teniu pensat renovar alguna màquina a {name}?",
   "averia": "Hola, soc {f} de LamaLux (València). Tenim rentadores i assecadores d'autoservei en magatzem i les munta el nostre equip. Teniu alguna màquina aturada a {name}?",
   "colada": "Hola, soc {f} de LamaLux (València). Canviem màquines sense canviar l'aspecte del local: les vinilem en el vostre color. Us ensenyo com quedarien a {name}?",
   "red": "Hola, soc {f} de LamaLux (València). Venem rentadores i assecadores d'autoservei amb pagament a terminis sense banc. Us passo les dades per comparar amb les màquines de la vostra xarxa?",
   "multi": "Hola, soc {f} de LamaLux (València). Portem màquines, muntatge i servei tècnic per a qui té diverses bugaderies. Parlo amb tu per a {name} o amb una altra persona?",
  },
  "l": {
   "mas": "Hola, soc {f} de LamaLux (València). Amb les nostres columnes hi caben més màquines a la mateixa paret. Ho he preparat per a {name}: {link} Us encaixa?",
   "renovar": "Hola, soc {f} de LamaLux (València). Rentadores i assecadores d'autoservei amb pagament a terminis sense banc. Ho he preparat per a {name}: {link} Us encaixa?",
   "averia": "Hola, soc {f} de LamaLux (València). Tenim màquines d'autoservei en magatzem i les munta el nostre equip. Ho he preparat per a {name}: {link} Us en fa falta alguna?",
   "colada": "Hola, soc {f} de LamaLux (València). Canviem màquines sense canviar l'aspecte del local. Ho he preparat per a {name}: {link} Us encaixa?",
   "red": "Hola, soc {f} de LamaLux (València). Per comparar amb les màquines de la vostra xarxa: pagament a terminis sense banc i muntatge amb equip propi. Aquí ho teniu: {link} Ho mirem?",
   "multi": "Hola, soc {f} de LamaLux (València). Màquines, muntatge i servei tècnic per a diverses bugaderies. Ho he preparat per a {name}: {link} Parlo amb tu o amb una altra persona?",
  },
  "again": "Hola de nou, soc {f} de LamaLux. Us deixo el resum per a {name}, per si us serveix: {link} Si no us interessa, digueu-m'ho i no escric més.",
  "yes": "Gràcies per respondre. Aquí ho teniu, preparat per a {name}: {link} Us truco i ho mirem en cinc minuts?",
 },
 "gl": {
  "q": {
   "mas": "Ola, son {f} de LamaLux (Valencia). Temos columnas lavadora + secadora que ocupan o oco dunha soa máquina, sen ancoraxes. Ensínovos como quedarían en {name}?",
   "renovar": "Ola, son {f} de LamaLux (Valencia). Vendemos lavadoras e secadoras de autoservizo con pagamento a prazos sen banco. Tedes pensado renovar algunha máquina en {name}?",
   "averia": "Ola, son {f} de LamaLux (Valencia). Temos lavadoras e secadoras de autoservizo en almacén e móntaas o noso equipo. Tedes algunha máquina parada en {name}?",
   "colada": "Ola, son {f} de LamaLux (Valencia). Cambiamos máquinas sen cambiar o aspecto do local: vinilámolas na vosa cor. Ensínovos como quedarían en {name}?",
   "red": "Ola, son {f} de LamaLux (Valencia). Vendemos lavadoras e secadoras de autoservizo con pagamento a prazos sen banco. Pásovos os datos para comparar coas máquinas da vosa rede?",
   "multi": "Ola, son {f} de LamaLux (Valencia). Levamos máquinas, montaxe e servizo técnico para quen ten varias lavanderías. Falo contigo para {name} ou con outra persoa?",
  },
  "l": {
   "mas": "Ola, son {f} de LamaLux (Valencia). Coas nosas columnas caben máis máquinas na mesma parede. Prepareino para {name}: {link} Encáixavos?",
   "renovar": "Ola, son {f} de LamaLux (Valencia). Lavadoras e secadoras de autoservizo con pagamento a prazos sen banco. Prepareino para {name}: {link} Encáixavos?",
   "averia": "Ola, son {f} de LamaLux (Valencia). Temos máquinas de autoservizo en almacén e móntaas o noso equipo. Prepareino para {name}: {link} Fáivos falta algunha?",
   "colada": "Ola, son {f} de LamaLux (Valencia). Cambiamos máquinas sen cambiar o aspecto do local. Prepareino para {name}: {link} Encáixavos?",
   "red": "Ola, son {f} de LamaLux (Valencia). Para comparar coas máquinas da vosa rede: pagamento a prazos sen banco e montaxe con equipo propio. Aquí está: {link} Vémolo?",
   "multi": "Ola, son {f} de LamaLux (Valencia). Máquinas, montaxe e servizo técnico para varias lavanderías. Prepareino para {name}: {link} Falo contigo ou con outra persoa?",
  },
  "again": "Ola de novo, son {f} de LamaLux. Déixovos o resumo para {name}, por se vos serve: {link} Se non vos interesa, dicídemo e non escribo máis.",
  "yes": "Grazas por responder. Aquí o tedes, preparado para {name}: {link} Chámovos e vémolo en cinco minutos?",
 },
}
# Тема письма: короткая, как от человека, с названием прачечной
SUBJECT = {
 "es": {"mas": "{name}: más máquinas en la misma pared", "renovar": "{name}: ¿renováis alguna máquina?", "averia": "{name}: ¿alguna máquina parada?",
        "colada": "{name}: cambiar máquinas sin cambiar el local", "red": "{name}: datos para comparar", "multi": "{name}: máquinas y servicio técnico",
        "again": "{name}: el resumen", "yes": "{name}: aquí lo tenéis"},
 "ca": {"mas": "{name}: més màquines a la mateixa paret", "renovar": "{name}: renoveu alguna màquina?", "averia": "{name}: alguna màquina aturada?",
        "colada": "{name}: canviar màquines sense canviar el local", "red": "{name}: dades per comparar", "multi": "{name}: màquines i servei tècnic",
        "again": "{name}: el resum", "yes": "{name}: aquí ho teniu"},
 "gl": {"mas": "{name}: máis máquinas na mesma parede", "renovar": "{name}: renovades algunha máquina?", "averia": "{name}: algunha máquina parada?",
        "colada": "{name}: cambiar máquinas sen cambiar o local", "red": "{name}: datos para comparar", "multi": "{name}: máquinas e servizo técnico",
        "again": "{name}: o resumo", "yes": "{name}: aquí o tedes"},
}
VARIANTS = ("q", "l")
VARIANT_RU = {"q": "Вопрос без ссылки", "l": "Сразу со ссылкой"}
FALLBACK_NAME = {"es": "vuestra lavandería", "ca": "la vostra bugaderia", "gl": "a vosa lavandería"}
BAJA = {"es": "Si no quieres recibir más mensajes, responde BAJA.", "ca": "Si no vols rebre més missatges, respon BAIXA.",
        "gl": "Se non queres recibir máis mensaxes, responde BAIXA."}
GENERIC = re.compile(r"^(lavander[ií]a|bugaderia|laundry|lavadero|autoservicio|auto ?servicio|self[- ]?service|24 ?h|de|la|el|\W)+$", re.I)


def nice_name(name, lang):
    """Имя прачечной для текста. Безликое («Lavandería autoservicio.») меняем на «ваша прачечная»."""
    n = re.sub(r"\s+", " ", (name or "").strip(" .·-|"))
    if not n or GENERIC.match(n) or len(n) > 48:
        return FALLBACK_NAME.get(lang, FALLBACK_NAME["es"])
    return n


def message(lang, offer, name, link, firmante, step=1, variant="q", kind=None):
    """Тема и текст. step 1: первое сообщение (variant q или l); step 2: напоминание; kind="yes": ответ со ссылкой."""
    lang = lang if lang in WA else "es"
    key = kind or ("again" if step >= 2 else None)
    nm = nice_name(name, lang)
    if key:
        tpl, skey = WA[lang][key], key
    else:
        v = WA[lang][variant if variant in VARIANTS else "q"]
        skey = offer if offer in v else "renovar"
        tpl = v[skey]
    subj = SUBJECT[lang][skey].format(name=nm)
    subj = subj[0].upper() + subj[1:]
    return subj, tpl.format(f=firmante, name=nm, link=link)


def words(body):
    return len(re.sub(r"https?://\S+", "", body).split())


def email_body(lang, body, firmante, tel):
    lang = lang if lang in BAJA else "es"
    return f"{body}\n\n{firmante}\nLamaLux · {tel} · lamalux.online\n\n{BAJA[lang]}"


def wa_link(mobile, body):
    num = re.sub(r"\D", "", (mobile or "").split()[0] if (mobile or "").split() else "")
    if len(num) == 9:
        num = "34" + num
    return f"https://wa.me/{num}?text={quote(body)}" if num else ""
