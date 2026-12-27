"""Piezas ligeras del domingo 27-dic-2026 (community manager + diseñador) para llenar la semana 28-dic a 3-ene. ESTILO EXPEDIENTE.
Sin datos jurídicos nuevos ni casos reales; solo humor del litigio y la fecha ya verificada del regreso (martes 12 de enero).
  inocentes   · lun 28-dic · Inocentadas del litigante (carrusel 5 + video TikTok con música)
  propositos  · mié 30-dic · Propósitos 2027 de un litigante (post 1 + video TikTok con música)
  anonuevo    · vie 1-ene  · Feliz 2027: los juzgados vuelven el martes 12 (post 1 + video TikTok con música)
  historias   · lun 28-dic encuesta · jue 31-dic recordatorio del calendario 2027
Uso: python3 semana_2026-12-27.py [nombres]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, cierre, historia, shoot, render_reel
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')
def H(t, s=104, mt=60): return f'<div class="h" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def P(t, s=50, mt=50): return f'<div class="p" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def N(t, s=50, mt=60): return f'<div class="note" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def hl(t): return f'<span class="hl">{t}</span>'
def checks(items, t=44, pad=22):
    return '<div style="margin-top:30px">' + "".join(
        f'<div class="row" style="padding:{pad}px 0"><div class="d" style="font-size:44px;min-width:70px">☐</div>'
        f'<div class="t" style="font-size:{t}px">{x}</div></div>' for x in items) + '</div>'

INO = "font-size:64px;bottom:150px;right:70px"

# ---------------- Inocentadas del litigante (lun 28-dic) ----------------
M = 5
INO_TXT = [
 ("Folio 2 · Portal", f'El portal cargó {hl("a la primera.")}', "Sin captcha. Sin «intente más tarde»."),
 ("Folio 3 · Honorarios", f'El cliente pagó {hl("antes de la audiencia.")}', "Y sin preguntar «¿eso no era incluido?»."),
 ("Folio 4 · Radicado", f'Copiaste los {hl("23 dígitos")} sin equivocarte en uno.', "A la primera. Sin mirar dos veces."),
]
INOCENTES = [portada("28 de diciembre", f'Inocentadas {hl("del litigante")}', sub="Tres cosas que este año sí pasaron. ¿O no?", folio=(1, M), size=124)]
for i, (k, t, s) in enumerate(INO_TXT, 2):
    INOCENTES.append(lamina(k, H(t, 100, 60) + P(s, 46, 50), folio=(i, M), sello="¡INOCENTE!", sello_style=INO))
INOCENTES.append(cierre("Folio 5 · Cierre", f'Lo que no es inocentada: {hl("el reporte llega todos los días.")}',
                        sub="Haya o no novedades, también en vacancia.", folio=(M, M), sello="", frase_size=74))
INOCENTES_TT = [(4200, A(portada("28 de diciembre", f'Inocentadas {hl("del litigante")}', sub="¿Cuál te creíste?", sello="", size=140, tall=True)))]
for k, t, s in INO_TXT:
    INOCENTES_TT.append((4200, A(lamina(k.split(" · ")[1], H(t, 116, 0) + P(s, 54, 60), tall=True, sello="¡INOCENTE!", sello_style="font-size:72px;bottom:260px;right:70px"))))
INOCENTES_TT.append((4200, A(cierre("Cierre", f'Lo que no es inocentada: {hl("el reporte llega todos los días.")}', sub="Haya o no novedades.", sello="", tall=True, frase_size=92))))

# ---------------- Propósitos 2027 (mié 30-dic) ----------------
PROP = ["Revisar los estados antes del primer tinto.", "No dejar el memorial para el último minuto.",
        "Guardar los radicados en un solo lugar (no en 4 pósits).", "Contestarle al cliente antes de que pregunte.",
        "Descansar la próxima vacancia. De verdad."]
PROPOSITOS = [lamina("EXPEDIENTE · 2027", H(f'Propósitos 2027 {hl("de un litigante")}', 92, 40) + checks(PROP, 40, 18)
              + N("¿Cuál vas a romper primero?", 44, 40), sello="", sello_style="")]
PROPOSITOS_TT = [
 (3800, A(portada("2027", f'Propósitos 2027 {hl("de un litigante")}', sub="¿Cuál rompes primero?", sello="", size=130, tall=True))),
 (5200, A(lamina("Propósitos 1 a 3", checks(PROP[:3], 52, 34), tall=True))),
 (4600, A(lamina("Propósitos 4 y 5", checks(PROP[3:], 52, 34), tall=True))),
 (4200, A(cierre("Cierre", f'El primero ya tiene ayuda: {hl("el reporte llega cada día al correo.")}', sello="", tall=True, frase_size=88))),
]

# ---------------- Feliz 2027 (vie 1-ene) ----------------
ANONUEVO = [lamina("EXPEDIENTE · 1 ENE", H(f'Feliz {hl("2027.")}', 150, 50)
            + P("Hoy es festivo y seguimos en vacancia.", 50, 50)
            + N("Los despachos vuelven el <b>martes 12 de enero</b>. El lunes 11 también es festivo.", 46, 60)
            + P("Descansa. El reporte de JustiBot te espera al volver.", 42, 50),
            sello="FELIZ AÑO ✓", sello_style="font-size:44px;top:70px;bottom:auto;right:50px")]
ANONUEVO_TT = [
 (3600, A(portada("1 de enero", f'Feliz {hl("2027.")}', sub="Todavía en vacancia.", sello="", size=170, tall=True))),
 (4600, A(lamina("La vuelta", H(f'Los despachos vuelven el {hl("martes 12 de enero.")}', 104, 0) + N("El lunes 11 también es festivo.", 56, 70), tall=True))),
 (4200, A(cierre("Cierre", f'Descansa. {hl("El reporte te espera al volver.")}', sello="", tall=True, frase_size=96))),
]

# ---------------- Historias ----------------
HIST_ENC = [historia("ENCUESTA · VACANCIA", f'¿Ya abriste {hl("un portal")} en vacancia?', texto="Sin juicios. Aquí todos somos litigantes.", size=104)]
HIST_CAL = [historia("NUEVO CARRUSEL", f'Los {hl("19 festivos")} de 2027, en un solo carrusel.', texto="Guárdalo para tus términos.", size=100, sticker="Míralo aquí ↓")]

def run(names):
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "inocentes" in names:
            shoot(b, "inocentes", INOCENTES); render_reel(b, "inocentes_tiktok", INOCENTES_TT)
        if "propositos" in names:
            shoot(b, "propositos", PROPOSITOS); render_reel(b, "propositos_tiktok", PROPOSITOS_TT)
        if "anonuevo" in names:
            shoot(b, "anonuevo", ANONUEVO); render_reel(b, "anonuevo_tiktok", ANONUEVO_TT)
        if "historias" in names:
            shoot(b, "historia_encuesta", HIST_ENC, 1920); shoot(b, "historia_calendario", HIST_CAL, 1920)
        b.close()

if __name__ == "__main__":
    run(sys.argv[1:] or ["inocentes", "propositos", "anonuevo", "historias"])
