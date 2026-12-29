"""Diseños del martes 29-dic-2026 (diseñador, piezas de marca de enero; el carrusel de premios del mismo día está en semana_2026-12-29.py). ESTILO EXPEDIENTE. Textos de los guiones aprobados por Carol el 29-dic:
  faltan9   · dom 3-ene  · Faltan 9 días (reel de humor con voz)
  reto4     · sáb 9-ene  · Reto #4: notificado el martes 12, ¿cuándo vence? (reel con voz + Short)
  primero   · lun 11-ene · 12 de enero: lo primero que revisas al volver (carrusel 7 + TikTok con música)
  sn5       · mié 13-ene · Sin novedad, doctor ep. 5 (reel con voz)
  trad4     · sáb 16-ene · Traductor de la Rama ep. 4 (reel con voz)
  sn6       · mié 20-ene · Sin novedad, doctor ep. 6 (reel con voz)
  reto23    · sáb 23-ene · Reto: los 23 dígitos (reel con voz + Short)
  union     · mié 27-ene · Unión marital o sociedad de hecho (carrusel 7 + TikTok con música)
  pestanas  · sáb 30-ene · Pestañas anónimas ep. 1 (reel de humor con voz)
Los reels con voz salen aquí SIN voz; la voz se pone en el PC de Carol con herramientas/voz_reels/semana_2026-12-29.json
(este script lo escribe con la misma duración de cada escena: python3 semana_2026-12-29-enero.py json).
Uso: python3 semana_2026-12-29-enero.py [nombres] [prueba] [json]
"""
import re, sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, concepto, cierre, shoot, render_reel, LOGO, HEAD, OUT, ANIM_JS
from playwright.sync_api import sync_playwright
from ilu_premios import REGALOS

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row|ilu)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')
def H(t, s=104, mt=60): return f'<div class="h" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def P(t, s=50, mt=50): return f'<div class="p" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def N(t, s=50, mt=60, extra=""): return f'<div class="note" style="font-size:{s}px;margin-top:{mt}px;{extra}">{t}</div>'
def S(t, s=34, mt=30): return f'<div class="small" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def BIG(t, s=200, mt=50): return f'<div class="big" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def LBL(t, mt=40): return f'<div class="lbl" style="margin-top:{mt}px">{t}</div>'
def hl(t): return f'<span class="hl">{t}</span>'
def ST(t, s=56, extra=""):  # sello en el flujo del texto (no tapa nada)
    return (f'<div class="stamp" style="position:relative!important;right:auto;bottom:auto;display:inline-block;align-self:flex-start;'
            f'font-size:{s}px;margin-top:50px;{extra}">{t}</div>')
def rows(items, d=32, t=40, dmin=210, pad=16):
    return '<div style="margin-top:30px">' + "".join(
        f'<div class="row" style="padding:{pad}px 0"><div class="d" style="font-size:{d}px;min-width:{dmin}px">{a}</div>'
        f'<div class="t" style="font-size:{t}px">{b}</div></div>' for a, b in items) + '</div>'
MONO = "font-family:'IBM Plex Mono',monospace;font-weight:500"

# ---- dibujos propios (vector simple, sin marcas ajenas ni IA) ----
def DOCTOR(w=360, ceno=True):
    cejas = ('<path d="M150 112 L178 122" stroke="#0a1525" stroke-width="7" stroke-linecap="round"/>'
             '<path d="M230 112 L202 122" stroke="#0a1525" stroke-width="7" stroke-linecap="round"/>') if ceno else ""
    return (f'<svg class="ilu" width="{w}" viewBox="0 0 380 380" xmlns="http://www.w3.org/2000/svg">'
            '<circle cx="190" cy="140" r="78" fill="#cbd5e1"/>'
            '<path d="M60 380 C60 280 120 240 190 240 C260 240 320 280 320 380 Z" fill="#1e293b"/>'
            '<path d="M168 244 L190 300 L212 244 Z" fill="#f6f1e4"/><path d="M184 252 L196 252 L200 320 L190 334 L180 320 Z" fill="#1d4ed8"/>'
            '<circle cx="164" cy="142" r="7" fill="#0a1525"/><circle cx="216" cy="142" r="7" fill="#0a1525"/>' + cejas +
            '<path d="M168 182 Q190 172 212 182" stroke="#0a1525" stroke-width="6" fill="none" stroke-linecap="round"/></svg>')

def SOBRE(w=420, txt="Reporte del día"):
    return (f'<svg class="ilu" width="{w}" viewBox="0 0 420 280" xmlns="http://www.w3.org/2000/svg">'
            '<rect x="10" y="20" width="400" height="250" rx="18" fill="#fff" stroke="#1d4ed8" stroke-width="8"/>'
            '<path d="M14 28 L210 160 L406 28" fill="none" stroke="#1d4ed8" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="60" y="196" width="300" height="50" rx="10" fill="#fde047"/>'
            f'<text x="210" y="231" text-anchor="middle" font-family="Inter,sans-serif" font-weight="900" font-size="28" fill="#0a1525">{txt}</text></svg>')

def TAB(nombre, activo=False, w=380):
    bg = "#1d4ed8" if activo else "#fff"; fg = "#fff" if activo else "#0a1525"
    return (f'<div style="display:inline-flex;align-items:center;gap:18px;background:{bg};color:{fg};border:4px solid #1d4ed8;'
            f'border-radius:26px 26px 0 0;padding:22px 30px;font-weight:900;font-size:40px;min-width:{w}px;box-shadow:0 10px 20px rgba(10,21,37,.15)">'
            f'<span style="width:22px;height:22px;border-radius:50%;background:{"#fde047" if activo else "#94a3b8"};display:inline-block"></span>{nombre}'
            f'<span style="margin-left:auto;opacity:.6">×</span></div>')

def CIRCULO(activa=None):
    """Círculo de terapia: tres pestañas «sentadas» alrededor de un moderador (silla vacía en el centro)."""
    pos = {"SAMAI": (40, 40), "Consulta de Procesos": (300, 330), "SIUGJ": (40, 620)}
    out = '<div class="ilu" style="position:relative;height:820px;margin-top:40px">'
    out += ('<div style="position:absolute;left:250px;top:150px;width:420px;height:420px;border-radius:50%;'
            'border:6px dashed rgba(10,21,37,.25)"></div>')
    for n, (x, y) in pos.items():
        up = activa == n
        out += (f'<div style="position:absolute;left:{x}px;top:{y - (40 if up else 0)}px;transform:rotate({-3 if up else 2}deg);'
                f'{"scale:1.08;" if up else "opacity:.8;"}">{TAB(n, up, 340)}'
                f'<div style="height:16px;width:180px;margin:0 0 0 70px;background:#64748b;border-radius:6px"></div></div>')
    return out + '</div>'

def MUG(w=420):
    L = LOGO
    return (f'<svg class="ilu" width="{w}" viewBox="0 0 520 300" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
            '<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0b1730"/><stop offset=".3" stop-color="#1e3a8a"/>'
            '<stop offset=".42" stop-color="#3b6fe0"/><stop offset=".7" stop-color="#16295e"/><stop offset="1" stop-color="#0a1525"/></linearGradient>'
            '<linearGradient id="pz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset=".4" stop-color="#94a3b8"/>'
            '<stop offset=".55" stop-color="#e2e8f0"/><stop offset="1" stop-color="#1e293b"/></linearGradient></defs>'
            '<ellipse cx="200" cy="282" rx="170" ry="14" fill="#0a1525" opacity=".2"/>'
            '<path d="M270 90 C350 90 350 210 270 210" fill="none" stroke="#1e3a8a" stroke-width="26"/>'
            '<rect x="60" y="40" width="220" height="240" rx="26" fill="url(#mg)"/>'
            '<ellipse cx="170" cy="44" rx="110" ry="16" fill="#0a1525"/>'
            '<circle cx="170" cy="160" r="54" fill="#0a1525" opacity=".7"/>'
            f'<image href="{L}" xlink:href="{L}" x="128" y="122" width="84" height="76" preserveAspectRatio="xMidYMid meet"/>'
            '<g transform="rotate(-28 420 220)"><rect x="330" y="210" width="200" height="18" rx="9" fill="url(#pz)"/>'
            '<polygon points="530,212 556,219 530,226" fill="#94a3b8"/><rect x="350" y="204" width="60" height="7" rx="3" fill="#cbd5e1"/></g></svg>')

# ================= FALTAN 9 DÍAS (dom 3-ene) =================
FALTAN9 = [
 ("Domingo tres de enero. Faltan nueve días para que vuelvan los juzgados. Tu cerebro ya empezó.",
  A(portada("Cuenta regresiva", f'Faltan {hl("9 días")} para que vuelvan los juzgados.', sub="Domingo 3 de enero.", sello="", size=132, tall=True))),
 ("Lunes: sigues de vacaciones. Oficialmente.",
  A(lamina("Lunes 4", BIG("Lunes 4", 200, 0) + H(f'Sigues de {hl("vacaciones.")}', 110, 40) + ST("OFICIALMENTE", 70), tall=True))),
 ("Miércoles: abres el portátil. Solo para mirar.",
  A(lamina("Miércoles 6", BIG("Miércoles&nbsp;6", 150, 0) + H(f'Abres el portátil. {hl("Solo para mirar.")}', 110, 40), tall=True))),
 ("Viernes: ordenas el Excel heredado.",
  A(lamina("Viernes 8", BIG("Viernes&nbsp;8", 180, 0) + H(f'Ordenas el {hl("Excel heredado.")}', 110, 40)
        + N('Pestaña «final_final_2»', 60, 80), tall=True))),
 ("Lunes once: festivo de Reyes. Tú ya tienes el café listo.",
  A(lamina("Lunes 11 · Festivo", BIG("Lunes 11", 200, 0) + H("Festivo de Reyes.", 100, 40) + H(f'Tú ya tienes {hl("el café listo.")}', 100, 30), tall=True))),
 ("Martes doce: vuelven los juzgados. Y el reporte, que llegó todos los días, te dice qué se movió.",
  A(lamina("Martes 12", BIG("Martes&nbsp;12", 170, 0) + H(f'{hl("Vuelven los juzgados.")}', 110, 40)
        + P("El reporte, que llegó <b>todos los días</b>, te dice qué se movió.", 58, 50), tall=True))),
 ("¿Cuántos días te faltan a ti?",
  A(cierre("Cierre", f'¿Cuántos días {hl("te faltan a ti?")}', sello="", tall=True, frase_size=112))),
]

# ================= RETO #4 (sáb 9-ene) =================
OPC4 = [("A", "jueves 14"), ("B", "viernes 15"), ("C", "lunes 18")]
def opciones(items, marca=None, tach=None, s=96):
    out = '<div style="margin-top:40px">'
    for k, v in items:
        style = "text-decoration:line-through;text-decoration-thickness:10px;text-decoration-color:#dc2626;opacity:.55" if tach and k in tach else ""
        txt = hl(v) if marca == k else v
        out += (f'<div class="row" style="padding:34px 0;align-items:center"><div style="font-weight:900;font-size:{s+20}px;color:#1d4ed8;min-width:150px;line-height:1">{k}</div>'
                f'<div style="font-weight:900;font-size:{s}px;line-height:1.05;{style}">{txt}</div></div>')
    return out + '</div>'
def cuenta(n, serie):
    return lamina(serie, f'<div style="display:flex;align-items:center;justify-content:center;height:1150px">'
                  f'<div style="font-weight:900;font-size:620px;color:#1d4ed8;line-height:1">{n}</div></div>', tall=True)
RETO4 = [
 ("Volvieron los juzgados. Te notifican por estado el martes doce de enero. Término de tres días. ¿Cuándo vence?",
  A(portada("Reto del sábado #4", f'Te notifican por estado el {hl("martes 12 de enero.")}', sub="Término: <b>3 días</b>. ¿Cuándo vence?", sello="", size=120, tall=True))),
 ("¿A, jueves catorce; B, viernes quince; o C, lunes dieciocho? Tienes tres segundos.",
  A(lamina("¿Cuándo vence?", H("Notificado el martes 12 · 3&nbsp;días", 56, 0) + opciones(OPC4), tall=True))),
 ("", cuenta(3, "Reto #4")), ("", cuenta(2, "Reto #4")), ("", cuenta(1, "Reto #4")),
 ("Viernes quince. Corre desde el día siguiente: miércoles, jueves y viernes.",
  A(lamina("Respuesta", BIG("B", 260, 0) + H(hl("Viernes 15 de enero"), 104, 20)
        + rows([("Mié 13", "día 1"), ("Jue 14", "día 2"), ("Vie 15", hl("día 3 · vence"))], d=48, t=62, dmin=300, pad=26), tall=True))),
 ("Y la calculadora de términos de JustiBot ya descuenta la vacancia y los festivos.",
  A(lamina("La regla", N("CGP, art. 118: el término corre desde el <b>día siguiente</b> a la notificación.", 64, 0)
        + H(f'La calculadora de términos {hl("descuenta vacancia y festivos.")}', 90, 90), tall=True))),
 ("¿Acertaste? A, B o C.",
  A(cierre("Cierre", f'¿Acertaste? {hl("A, B o C.")}', sello="", tall=True, frase_size=124))),
]

# ================= LO PRIMERO QUE REVISAS AL VOLVER (lun 11-ene, carrusel) =================
M = 7
PRIMERO = [
 portada("Vuelta de vacancia", f'Tres semanas sin juzgados. {hl("Esta es la lista del martes 12.")}', folio=(1, M), size=104),
 lamina("Folio 2 · Las fechas", rows([("Vacancia", "20 de diciembre → 10 de enero"), ("Lunes 11", "Festivo de Reyes"),
        ("Martes 12", hl("Vuelven los despachos"))], d=34, t=54, dmin=250, pad=40), folio=(2, M)),
 lamina("Folio 3 · Los términos", H(f'Los días de vacancia {hl("no se cuentan.")}', 96, 50)
        + P("Lo que corría el 18 de diciembre sigue contando desde el 12.", 54, 60) + S("CGP, art. 118", 34, 60), folio=(3, M)),
 lamina("Folio 4 · El correo", P("El correo de los juzgados no recibió ni envió hasta el 11 de enero, 23:59.", 52, 40)
        + H(f'¿Mandaste algo en vacancia? {hl("Reenvíalo.")}', 92, 50) + S("Circular PCSJC26-51", 34, 50), folio=(4, M)),
 lamina("Folio 5 · Lo que sí se movió", P("Tutelas, hábeas corpus y despachos de turno siguieron trabajando.", 54, 40)
        + H(f'{hl("Revisa si hubo actuaciones")} en esos procesos.', 92, 50), folio=(5, M)),
 concepto("Folio 6 · La cuenta", "TÉRMINOS", "La calculadora de términos de JustiBot ya descuenta la vacancia y los festivos.",
          nota="Y el reporte llegó todos los días.", folio=(6, M), big_size=170),
 cierre("Folio 7 · Cierre", f'Guárdalo y {hl("mándaselo a tu colega.")}', sub="¿Qué es lo primero que revisas el 12?", folio=(M, M), frase_size=92),
]

# ================= SIN NOVEDAD EP. 5 (mié 13-ene) =================
PORTALES = ('<div style="display:flex;flex-direction:column;gap:30px;margin-top:40px">' + "".join(
    f'<div class="a">{TAB(n, i == 2, 640)}</div>' for i, n in enumerate(["Consulta de Procesos", "SAMAI", "SIUGJ"])) + '</div>')
CAPTCHA = ('<div class="a" style="margin-top:50px;background:#fff;border:4px solid #cbd5e1;border-radius:18px;padding:30px 36px">'
           f'<div style="{MONO};font-size:30px;color:#64748b">Escribe el texto de la imagen</div>'
           '<div style="margin-top:20px;height:110px;border-radius:12px;background:repeating-linear-gradient(115deg,#cbd5e1 0 14px,#e2e8f0 14px 28px);'
           'display:flex;align-items:center;justify-content:center;font-weight:900;font-size:70px;letter-spacing:.3em;color:#475569;font-style:italic">x7Qk9</div>'
           f'<div style="margin-top:24px;{MONO};font-size:34px;color:#0a1525;filter:blur(7px)">00000 00 00 000 0000 00000 00</div></div>')
SN5 = [
 ("Martes doce. Vuelven los juzgados. Parte del día: sin novedad, doctor.",
  A(portada("Sin novedad · Ep. 5", f'Martes 12. Parte del día: {hl("sin novedad.")}', sello="", size=130, tall=True))),
 ("Y el doctor… no se lo cree.",
  A(lamina("El doctor", f'<div class="ilu" style="margin-top:0">{DOCTOR(420)}</div>' + '<div class="bubble">¿Sin novedad? ¿El primer día?</div>', tall=True))),
 ("Abre Consulta de Procesos. Luego SAMAI. Luego SIUGJ. Un captcha. Otro.",
  lamina("Tres pestañas", PORTALES + CAPTCHA + S("Radicado ficticio y pixelado", 30, 20), tall=True)),
 ("Dos horas después: nada. Todo coincide con el parte.",
  A(lamina("Dos horas después", BIG("+2 h", 300, 0) + H(f'Nada. {hl("Todo coincide con el parte.")}', 100, 50) + ST("COINCIDE", 80), tall=True))),
 ("Sin novedad era sin novedad. El reporte llega todos los días, haya o no novedades.",
  A(lamina("El reporte", H(f'Sin novedad {hl("era sin novedad.")}', 110, 0) + P("El reporte llega <b>todos los días</b>, haya o no novedades.", 64, 60)
        + f'<div class="ilu" style="margin-top:60px">{SOBRE(520)}</div>', tall=True))),
 ("¿Tú también revisas igual?",
  A(cierre("Cierre", f'¿Tú también {hl("revisas igual?")}', sub="Sí o no.", sello="", tall=True, frase_size=116, sub_size=60))),
]

# ================= TRADUCTOR DE LA RAMA EP. 4 (sáb 16-ene) =================
def trad(k, termo, entiendes, es, art):
    return A(lamina(k, H(termo, 104, 0)
        + LBL("Lo que entiendes", 50) + f'<div class="bubble" style="margin-top:20px;font-size:56px">{entiendes}</div>'
        + LBL("Lo que es", 60) + P(es, 54, 20) + S(art, 36, 40), tall=True))
TRAD4 = [
 ("Traductor de la Rama, episodio cuatro. Versión vuelta de vacancia.",
  A(portada("Traductor · Ep. 4", f'Lo que dice el despacho {hl("y lo que entiendes tú.")}', sub="Versión vuelta de vacancia.", sello="", size=124, tall=True))),
 ("Ejecutoria: nadie fue ejecutado. La providencia quedó en firme: tres días después de notificada, si nadie la recurre.",
  trad("Folio 1 · Ejecutoria", "Ejecutoria", "¿Ejecutaron a alguien?",
       f'La providencia {hl("quedó en firme.")} Fuera de audiencia: 3 días después de notificada, si no hay recursos.', "CGP, art. 302")),
 ("Conducta concluyente: no es que te portaste bien. Si mencionas el auto en un escrito firmado, quedaste notificado ese día.",
  trad("Folio 2 · Conducta concluyente", "Conducta concluyente", "¿Me porté bien?",
       f'Mencionaste la providencia en un escrito firmado: {hl("quedaste notificado ese día.")} Si diste poder, cuando notifican el auto que reconoce personería.', "CGP, art. 301")),
 ("Desglose: te devuelven el documento original, por orden del juez. En el expediente queda la copia.",
  trad("Folio 3 · Desglose", "Desglose", "¿Desarmaron el expediente?",
       f'Te devuelven un documento que aportaste, {hl("por orden del juez,")} y en el expediente queda una copia.', "CGP, art. 116")),
 ("¿Cuál te confundió primero? Uno, dos o tres.",
  A(cierre("Cierre", f'¿Cuál te confundió primero? {hl("1,&nbsp;2&nbsp;o&nbsp;3.")}', sello="", tall=True, frase_size=104))),
]

# ================= SIN NOVEDAD EP. 6 (mié 20-ene) =================
DIAS = ["20 dic", "23 dic", "28 dic", "31 dic", "4 ene", "7 ene", "10 ene"]
CAL6 = ('<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin-top:40px">' + "".join(
    f'<div class="a" style="background:#fff;border:3px solid #cbd5e1;border-radius:14px;padding:20px 26px;display:flex;justify-content:space-between;align-items:center">'
    f'<span style="{MONO};font-size:36px;color:#1d4ed8">{d}</span><span style="font-weight:800;font-size:32px;color:#64748b;text-decoration:line-through">sin novedad</span></div>'
    for d in DIAS) + '</div>')
NOV = [("Auto admite demanda", "Proceso A"), ("Fijación en estado", "Proceso B"), ("Auto corre traslado", "Proceso C"),
       ("Al despacho", "Proceso D"), ("Auto fija fecha de audiencia", "Proceso E"), ("Fijación en estado", "Proceso F"), ("Auto requiere a la parte", "Proceso G")]
LISTA6 = ('<div style="margin-top:24px">' + "".join(
    f'<div class="row a" style="padding:18px 0;align-items:center"><div class="d" style="font-size:30px;min-width:200px">12-ene-2027</div>'
    f'<div class="t" style="font-size:42px">{a} <span style="font-weight:600;color:#64748b;font-size:32px">· {b}</span></div></div>' for a, b in NOV) + '</div>')
SN6 = [
 ("Tres semanas de vacancia. Tres semanas de «sin novedad, doctor».",
  A(portada("Sin novedad · Ep. 6", f'Tres semanas de {hl("sin novedad…")}', sello="", size=140, tall=True))),
 ("Todos los días, el mismo parte.",
  lamina("20 dic → 10 ene", H(f'Todos los días, {hl("el mismo parte.")}', 96, 0) + CAL6, tall=True)),
 ("Y un día de enero: siete novedades, doctor.",
  A(lamina("Parte del día", BIG("7", 520, 0) + H(f'{hl("novedades, doctor.")}', 120, 0), tall=True))),
 ("Cada una con su fecha y su descripción. Sin abrir un solo portal.",
  lamina("Reporte del día · ejemplo ficticio", '<div class="h a" style="font-size:72px;margin-top:0">Cada una con su fecha y su descripción.</div>' + LISTA6, tall=True)),
 ("Y para saber cuándo vence cada una, la calculadora de términos.",
  A(lamina("¿Cuándo vence?", H("¿Cuándo vence cada una?", 104, 0) + N("→ Calculadora de términos", 80, 80), tall=True))),
 ("¿Cuántas novedades te llegaron al volver?",
  A(cierre("Cierre", f'¿Cuántas novedades {hl("te llegaron al volver?")}', sub="Un número.", sello="", tall=True, frase_size=104, sub_size=60))),
]

# ================= RETO: LOS 23 DÍGITOS (sáb 23-ene) =================
RAD = [("A", "0500131039992027012340"), ("B", "05001310399920270123400"), ("C", "05001310399920720123400")]
def rad_rows(marca=None, notas=None):
    out = '<div style="margin-top:40px">'
    for k, v in RAD:
        bad = notas and k in notas
        num = (f'<span style="{MONO};font-size:44px;letter-spacing:0;{"text-decoration:line-through;text-decoration-color:#dc2626;text-decoration-thickness:6px;opacity:.6" if bad else ""}">'
               f'{hl(v) if marca == k else v}</span>')
        nota = f'<div style="font-weight:900;font-size:44px;color:#dc2626;margin-top:8px">{notas[k]}</div>' if bad else ""
        out += (f'<div class="row a" style="padding:34px 0;align-items:flex-start"><div style="font-weight:900;font-size:110px;color:#1d4ed8;min-width:120px;line-height:.9">{k}</div>'
                f'<div>{num}{nota}</div></div>')
    return out + '</div>'
RETO23 = [
 ("Nadie escribe un radicado bien a la primera. Pruébalo.",
  A(portada("Reto · Los 23 dígitos", f'Nadie escribe un radicado {hl("bien a la primera.")}', sub="Pruébalo.", sello="", size=128, tall=True))),
 ("Tres radicados. Solo uno está bien escrito. ¿A, B o C?",
  lamina("¿Cuál está bien escrito?", H("Solo uno está bien.", 96, 0) + rad_rows() + S("Radicados ficticios", 32, 30), tall=True)),
 ("", cuenta(5, "Reto · 23 dígitos")), ("", cuenta(4, "Reto · 23 dígitos")), ("", cuenta(3, "Reto · 23 dígitos")),
 ("", cuenta(2, "Reto · 23 dígitos")), ("", cuenta(1, "Reto · 23 dígitos")),
 ("Es la B. A la A le falta un cero. Y la C… es de dos mil setenta y dos.",
  lamina("Respuesta", '<div class="big a" style="font-size:240px;margin-top:0">B</div>' + rad_rows("B", {"A": "22 dígitos", "C": "año 2072"}), tall=True)),
 ("Con JustiBot lo cargas una vez, o importas tu Excel, y el reporte llega todos los días.",
  A(lamina("Una sola vez", N("Cargas el radicado una vez. El reporte llega todos los días.", 70, 0)
        + H(f'O {hl("importas tu Excel.")}', 110, 90), tall=True))),
 ("¿A, B o C?",
  A(cierre("Cierre", f'¿Qué respondiste? {hl("A, B o C.")}', sello="", tall=True, frase_size=120))),
]

# ================= UNIÓN MARITAL O SOCIEDAD DE HECHO (mié 27-ene, carrusel) =================
M = 7
def dos(a_t, a_x, b_t, b_x):
    caja = lambda t, x: (f'<div style="background:#fff;border:3px solid #cbd5e1;border-radius:16px;padding:30px 34px;margin-top:30px">'
                         f'<div style="font-weight:900;font-size:48px;color:#1d4ed8">{t}</div><div class="p" style="font-size:44px;margin-top:12px">{x}</div></div>')
    return caja(a_t, a_x) + caja(b_t, b_x)
UNION = [
 portada("Familia", f'Unión marital o sociedad de hecho: {hl("no es lo mismo.")}', folio=(1, M), size=100),
 lamina("Folio 2 · Qué es", dos("Unión marital", f'Comunidad de vida {hl("permanente y singular,")} sin estar casados.',
        "Sociedad de hecho", f'Una {hl("asociación económica:")} aportes y negocio común.') + S("Ley 54 de 1990, art. 1", 32, 30), folio=(2, M)),
 lamina("Folio 3 · Qué nace", H(f'De la unión marital puede nacer la {hl("sociedad patrimonial.")}', 84, 40)
        + P("Se presume con <b>2 años</b> de unión.", 58, 50) + S("Ley 54 de 1990, art. 2", 34, 50), folio=(3, M)),
 concepto("Folio 4 · Qué se prueba", "APORTES", f'Sociedad de hecho: aportes + actividad económica común + {hl("ánimo de asociarse.")}',
          nota="Convivir es indicio. No basta.", folio=(4, M), big_size=158),
 lamina("Folio 5 · El plazo", BIG("1 año", 230, 20)
        + P("para disolver y liquidar la sociedad patrimonial, desde la separación, el matrimonio con un tercero o la muerte.", 50, 40)
        + S("Ley 54 de 1990, art. 8", 34, 40), folio=(5, M)),
 lamina("Folio 6 · Lo que dijo la Corte", H(f'SC056-2026', 110, 40)
        + P(f'Años de convivencia {hl("no convierten por sí solos")} a la pareja en socia.', 58, 40) + S("Corte Suprema, Sala Civil", 34, 50), folio=(6, M)),
 cierre("Folio 7 · Cierre", f'Guárdalo {hl("antes de tu próxima demanda.")}', folio=(M, M), frase_size=88),
]

# ================= PESTAÑAS ANÓNIMAS EP. 1 (sáb 30-ene) =================
def dice(n, frase):
    return f'<div class="bubble" style="font-size:56px;margin-top:10px"><div class="who"><i></i>{n}</div>{frase}</div>'
PESTANAS = [
 ("Bienvenidas a Pestañas Anónimas. ¿Quién quiere empezar?",
  A(lamina("Pestañas anónimas · Ep. 1", H(f'Bienvenidas a {hl("Pestañas Anónimas.")}', 96, 40) + CIRCULO()
        + H("¿Quién quiere empezar?", 64, 0), tall=True)) + '<div class="clip"></div>'),
 ("Hola, soy la pestaña de SAMAI. Llevo veintiún días abierta.",
  A(lamina("Pestañas anónimas", CIRCULO("SAMAI") + dice("SAMAI", f'Llevo {hl("21 días abierta.")}'), tall=True))),
 ("A mí me recargan cada diez minutos. Y siempre me piden el captcha.",
  A(lamina("Pestañas anónimas", CIRCULO("Consulta de Procesos") + dice("CONSULTA DE PROCESOS", f'Me recargan cada 10 minutos. {hl("Y siempre el captcha.")}'), tall=True))),
 ("A mí me abrieron una vez… y me olvidaron.",
  A(lamina("Pestañas anónimas", CIRCULO("SIUGJ") + dice("SIUGJ", f'Me abrieron una vez… {hl("y me olvidaron.")}'), tall=True))),
 ("Tranquilas. Ahora el doctor recibe un correo cada día con lo que se movió. Ya pueden descansar.",
  A(lamina("¿Y quién las cierra?", H("¿Y quién las cierra?", 104, 0) + f'<div class="ilu" style="margin-top:60px">{SOBRE(640)}</div>'
        + P(f'Un correo cada día con lo que se movió. {hl("Ya pueden descansar.")}', 60, 60), tall=True))),
 ("¿Cuántas pestañas tienes abiertas ahora?",
  A(cierre("Cierre", f'¿Cuántas pestañas {hl("tienes abiertas ahora?")}', sub="Un número.", sello="", tall=True, frase_size=104, sub_size=60))),
]

# ---------------- registro ----------------
VOZ = {  # nombre: (carpeta final, escenas, música, música desde)
 "faltan9": ("2027-01/faltan-9-dias", "faltan_9_dias", FALTAN9, "bluelike_u-4-magic-keys-cute-bgm", 1.0),
 "reto4": ("2027-01/reto-4-vence-12-enero", "reto_4_vence_12_enero", RETO4, "businessstar-draupadix27s-challenge", 1.0),
 "sn5": ("2027-01/sin-novedad-ep5", "sin_novedad_ep5", SN5, "zephiramusic-tokyo-lofi", 1.0),
 "trad4": ("2027-01/traductor-rama-ep4", "traductor_rama_ep4", TRAD4, "bluelike_u-7-sunshine-pop-rock-instrumental", 1.0),
 "sn6": ("2027-01/sin-novedad-ep6", "sin_novedad_ep6", SN6, "apalonbeats-lofi-lofi-music-2", 1.0),
 "reto23": ("2027-01/reto-23-digitos", "reto_23_digitos", RETO23, "audioknap-the-hip-hop", 1.0),
 "pestanas": ("2027-01/pestanas-anonimas-ep1", "pestanas_anonimas_ep1", PESTANAS, "sigmamusicart-no-copyright-music", 1.0),
}
CARR = {"primero": ("lo_primero_al_volver", PRIMERO), "union": ("union_marital_sociedad_hecho", UNION)}

def ms_de(voz):
    """Duración de la escena según la frase (voz +28 %, ~17 caracteres por segundo). Sin voz: 1 s (cuenta regresiva)."""
    if not voz: return 1000
    return max(2600, int(round((len(voz) / 17.0 * 1000 + 700) / 100.0)) * 100)

def escenas(lista): return [(ms_de(v), h) for v, h in lista]

def escribir_json():
    out = []
    for k, (carpeta, nombre, lista, mus, desde) in VOZ.items():
        esc = [{"ms": ms_de(v) + (100 if i == 0 else 0), "voz": v, "cola_ms": 700 if i == len(lista) - 1 else 180} for i, (v, _) in enumerate(lista)]
        out.append({"nombre": nombre, "video": f"{carpeta}/{nombre}.mp4", "musica": f"musica/{mus}.mp3", "musica_desde": desde,
                    "salida": f"{carpeta}/{nombre}_voz.mp4", "voz": "yesser", "velocidad": 1.12, "rate": "+28%", "lead_ms": 80, "escenas": esc})
    p = pathlib.Path(__file__).parent / "voz_reels/semana_2026-12-29.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"); print("json:", p)

if __name__ == "__main__":
    what = sys.argv[1:] or [*CARR, *VOZ, "json"]
    if "json" in what: escribir_json()
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "prueba" in what:
            pg = b.new_page(viewport={"width": 1080, "height": 1920})
            for k, (_, _, lista, _, _) in VOZ.items():
                if any(x in VOZ for x in what) and k not in what: continue
                for i, (_, h) in enumerate(lista, 1):
                    f = OUT / f"_p_{k}.html"; f.parent.mkdir(exist_ok=True); f.write_text(HEAD(1080, 1920) + h + f"<script>{ANIM_JS}</script></body></html>")
                    pg.goto(f.as_uri()); pg.wait_for_timeout(300); pg.evaluate("setT(9000)"); pg.screenshot(path=str(OUT / f"p_{k}_{i}.png"))
            pg.close()
        for k, (n, sl) in CARR.items():
            if k in what: shoot(b, n, sl)
        if "prueba" not in what:
            for k, (carpeta, nombre, lista, _, _) in VOZ.items():
                if k in what: render_reel(b, nombre, escenas(lista))
        b.close()
    print("listo", what)
