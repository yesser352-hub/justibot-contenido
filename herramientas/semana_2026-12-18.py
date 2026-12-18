"""18 al 20-dic-2026, a pedido de Carol. ESTILO EXPEDIENTE.
  1. correccion · El 17 de diciembre no cuenta (post IG/FB, historia y video para TikTok)
  2. lanzamiento · Referidos de Navidad, reel del domingo 20 (guiones/piezas/2026-12-20-referidos-regala-10-dias.md)
Uso: python3 semana_2026-12-18.py [correccion lanzamiento]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, cierre, historia, shoot, render_reel
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')

FECHAS = [("Lunes 14", "viernes 18 de dic."), ("Martes 15", "martes 12 de enero"),
          ("Miércoles 16", "miércoles 13 de enero"), ("Viernes 18", "jueves 14 de enero")]
def tabla(d=34, t=44, dmin=290, pad=17):
    return "".join(f'<div class="row" style="padding:{pad}px 0"><div class="d" style="font-size:{d}px;min-width:{dmin}px">{a}</div>'
                   f'<div class="t" style="font-size:{t}px;white-space:nowrap"><span class="hl">{b}</span></div></div>' for a, b in FECHAS)
TIT = 'Nos equivocamos: el 17 de diciembre <span class="hl" style="white-space:nowrap">no cuenta.</span>'
POR = 'Es el Día de la Rama Judicial. Los despachos no atienden y no corre en los términos de días.'

POST = [lamina("Expediente · Corrección",
    f'<div class="h" style="font-size:76px;margin-top:24px">{TIT}</div>'
    f'<div class="p" style="font-size:35px;margin-top:22px">{POR}</div>'
    '<div class="lbl" style="margin-top:26px;font-size:24px">Notificado → vence (3 días hábiles, CGP)</div>'
    + tabla() +
    '<div class="small" style="font-size:27px;margin-top:22px;padding-right:330px">Reemplaza la tabla del 17 de diciembre. Confirma siempre con tu despacho.</div>',
    sello="CORREGIDO ✓", sello_style="bottom:56px;right:46px;font-size:38px;border-width:6px")]
HIST = [historia("Expediente · Corrección", TIT, POR + '<div class="lbl" style="font-size:24px">Notificado → vence (3 días hábiles, CGP)</div><div>' + tabla(34, 42, 290, 20) + "</div>", size=84, sticker="Mira la publicación ↓")]
TT = [
 (4200, A(lamina("Expediente · Corrección", f'<div class="h" style="font-size:124px">{TIT}</div>', tall=True))),
 (4200, A(lamina("Por qué", f'<div class="h" style="font-size:88px">Es el <span class="hl">Día de la Rama Judicial.</span></div>'
    '<div class="p" style="font-size:58px">Los despachos no atienden y no corre en los términos de días.</div>', tall=True))),
 (7500, A(lamina("Notificado → vence", '<div class="lbl" style="font-size:32px;margin-bottom:20px">Término de 3 días hábiles, CGP</div>' + tabla(35, 43, 290, 34), tall=True))),
 (4200, A(cierre("Cierre", '¿Contabas el 17? <span class="hl">Sí o no.</span>', sub="Confirma siempre con tu despacho.", sello="CORREGIDO ✓", tall=True, frase_size=110, sub_size=50))),
]

def esc(k, h, nota="", size=116, pre=""):
    return A(lamina(k, pre + f'<div class="h" style="font-size:{size}px">{h}</div>'
             + (f'<div class="note" style="font-size:50px;margin-top:70px">{nota}</div>' if nota else ""), tall=True))
LANZ = [
 (3000, A(portada("Referidos", '¿Sabías que JustiBot tiene <span class="hl">plan de referidos?</span>', size=128, sello="", tall=True))),
 (2600, esc("Navidad", 'Este diciembre, <span class="hl">regalo para tus colegas.</span>', size=124)),
 (4600, esc("Con tu código", 'Cualquier plan gratis <span class="hl">hasta el 20 de enero.</span>', "<b>Con todo incluido,</b> también las superintendencias.", 120)),
 None,
 (4800, A(lamina("Tu comisión", '<div class="h" style="font-size:88px">Tú ganas el</div><div class="big" style="font-size:330px;margin-top:20px">15 %</div>'
    '<div class="p" style="font-size:58px">cuando tu colega pague, <span class="hl">cada mes</span> que siga siendo cliente.</div>', tall=True))),
 (4000, esc("Top 3 de afiliados", 'Premios y <span class="hl">meses gratis.</span>', "Cuentan los referidos que paguen hasta el <b>31 de enero.</b>", 128)),
 (4000, A(lamina("Tu código", '<div class="h" style="font-size:96px">Entra a la página y toca:</div>'
    '<div class="cta" style="font-size:54px;padding:40px 60px;margin-top:70px;align-self:flex-start">Quiero ser afiliado</div>'
    '<div class="p" style="font-size:56px;margin-top:70px">Y comparte tu código.</div>', tall=True))),
 (4000, A(cierre("Cierre", '¿A qué colega se lo mandas primero? <span class="hl">Etiquétalo.</span>', sello="", tall=True, frase_size=100))),
]
LANZ[3] = (3600, A(lamina("Registro", '<div class="h" style="font-size:78px">Se registran hasta el</div>'
    '<div class="big" style="font-size:210px;margin-top:30px">6 de<br>enero</div>'
    '<div class="p" style="font-size:58px;margin-top:60px">Y les dura <span class="hl">hasta el 20.</span></div>', tall=True)))

if __name__ == "__main__":
    what = sys.argv[1:] or ["correccion", "lanzamiento"]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "correccion" in what:
            shoot(b, "correccion_17dic", POST); shoot(b, "correccion_17dic_historia", HIST, 1920); render_reel(b, "correccion_17dic_tiktok", TT)
        if "lanzamiento" in what: render_reel(b, "referidos_lanzamiento", LANZ)
        b.close()
    print("listo")
