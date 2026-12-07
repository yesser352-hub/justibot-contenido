"""Semana del lunes 7 al sábado 12 de diciembre de 2026 (diseñador, jueves 3-dic). Primeras piezas en ESTILO EXPEDIENTE.
Textos tomados tal cual de los guiones aprobados (guiones/piezas/...):
  1. Lun 7  · Cuál es cuál: CPNU, SAMAI, SIUGJ y TYBA (carrusel 7 + video TikTok)
  2. Mar 8  · Objeción ep. 3 «Eso ya lo hace otra herramienta» (carrusel 4 + video TikTok)
  3. Mié 9  · Sin novedad, doctor ep. 3: el parte después del festivo (carrusel 5 + video TikTok)
  4. Jue 10 · Traductor de la Rama ep. 2 (reel ~21 s)
  5. Sáb 12 · Reto del sábado #3: ¿cuándo vence si te notifican el 16-dic? (reel ~21 s)
Uso: python3 semana_2026-12-07.py [cual objecion sinnovedad traductor reto]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, concepto, cierre, shoot, render_reel, LOGO
from playwright.sync_api import sync_playwright

def A(html):
    """Marca los bloques para que entren animados en los reels (y el sello caiga al final)."""
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')

# ---------- 1. Cuál es cuál ----------
M = 7
CUAL = [
 portada("Cuál es cuál", '<span class="hl">4 portales,</span> 4 nombres raros.',
         sub='<b style="font-weight:900;font-size:60px;color:#0a1525">¿Sabes dónde está tu proceso?</b>'
             '<div class="lbl" style="font-size:30px;margin-top:46px">CPNU · TYBA · SAMAI · SIUGJ</div>', folio=(1, M), size=110),
 concepto("Folio 2 · Rama Judicial", "CPNU",
          '<b style="font-weight:800">Consulta de Procesos Nacional Unificada.</b> La consulta de la Rama Judicial: buscas por radicado o por nombre de la parte.',
          nota="Muestra lo que registran los despachos con Justicia XXI.", folio=(2, M)),
 concepto("Folio 3 · Rama Judicial", "TYBA",
          '<b style="font-weight:800">Justicia Siglo XXI Web.</b> Ahí ves las actuaciones de los procesos que los despachos cargan en ese sistema.',
          folio=(3, M)),
 concepto("Folio 4 · Consejo de Estado", "SAMAI",
          'El sistema del Consejo de Estado y de toda la jurisdicción contencioso administrativa. <b style="font-weight:800">Expediente, consulta y radicación.</b>',
          nota="<b>Dato curioso:</b> no es una sigla, es una palabra inga que significa «conexión».", folio=(4, M)),
 concepto("Folio 5 · Rama Judicial", "SIUGJ",
          '<b style="font-weight:800">Sistema Integrado de Gestión Judicial.</b> El sistema nuevo de la Rama para todas las jurisdicciones.',
          nota="Llega por fases: empezó por lo laboral.", folio=(5, M)),
 lamina("Folio 6 · Ojo", '<div class="big" style="font-size:180px;margin-top:40px">Ojo</div>'
        '<div class="h" style="font-size:76px;margin-top:30px">Un proceso vive en <span class="hl">un solo sistema.</span></div>'
        '<div class="p" style="margin-top:34px">Si tu despacho pasó al SIUGJ, los procesos nuevos van allá; los que ya iban pueden seguir donde estaban.</div>'
        '<div class="note">Ante la duda, revisa el portal de tu despacho.</div>', folio=(6, M)),
 cierre("Folio 7 · Cierre", 'Guárdalo y <span class="hl">mándaselo al judicante.</span>',
        sub='JustiBot revisa por ti la Rama Judicial, SAMAI y SIUGJ, y te manda el reporte cada día.'
            '<div style="font-weight:900;color:#1d4ed8;margin-top:24px">¿En cuántos portales tienes procesos? Un número.</div>',
        folio=(M, M), frase_size=70),
]

# ---------- 2. Objeción ep. 3 ----------
M = 4
OBJECION = [
 portada("Objeción · ep. 3", "",
         sub='<div class="lbl" style="margin-top:70px">Comentario recibido</div>'
             '<div class="bubble" style="font-size:78px;margin-top:24px;padding:50px 54px"><div class="who"><i></i>Comentario</div>Eso ya lo hace otra herramienta.</div>',
         folio=(1, M)).replace('<div class="h" style="font-size:104px"></div>', ''),
 lamina("Folio 2 · Respuesta", '<div class="h" style="font-size:120px;margin-top:60px">Puede ser. Pero <span class="hl">¿te cobra por radicado?</span></div>', folio=(2, M)),
 lamina("Folio 3 · Cómo se paga", '<div class="h" style="font-size:84px">En JustiBot pagas <span class="hl">por plan,</span> no por radicado.</div>'
        '<div class="lbl" style="margin-top:56px">Plan Municipal</div><div class="big" style="margin-top:10px">50</div>'
        '<div class="p" style="margin-top:20px;font-size:52px;font-weight:800">radicados por $19.900 al mes.</div>', folio=(3, M)),
 cierre("Folio 4 · Cierre", 'Y el reporte llega <span class="hl">todos los días,</span> haya o no novedades.',
        sub='<b style="font-weight:900;color:#1d4ed8">¿Hoy pagas por radicado o por plan?</b>', folio=(M, M), frase_size=70),
]

# ---------- 3. Sin novedad, doctor ep. 3 ----------
M = 5
def reporte(filas, titulo="Reporte del día"):
    rows = "".join(f'<div class="row"><div class="d">{d}</div><div class="t">{t}</div></div>' for d, t in filas)
    return (f'<div style="margin-top:46px;background:#fff;border:3px solid #cbd5e1;border-radius:24px;padding:30px 40px 18px;'
            f'box-shadow:0 12px 26px rgba(10,21,37,.12)"><div class="lbl" style="margin-top:0">{titulo}</div>{rows}</div>')
SINNOVEDAD = [
 portada("Sin novedad, doctor · ep. 3", 'Miércoles 9. Volviste del puente. <span class="hl">Parte del día:</span> …', folio=(1, M), size=104).replace('class="kicker"', 'class="kicker" style="font-size:23px"'),
 lamina("Folio 2 · Lunes 7", '<div class="h" style="font-size:88px">Lunes 7: <span class="hl">dos actuaciones</span> registradas.</div>'
        '<div class="p">Fecha y descripción, en tu correo.</div>'
        + reporte([("07-dic-2026", "Auto que fija fecha de audiencia"), ("07-dic-2026", "Fijación en estado")],
                  "Reporte del día · ejemplo ficticio"), folio=(2, M)),
 lamina("Folio 3 · Martes 8, festivo", '<div class="big" style="font-size:150px;margin-top:40px">Festivo</div>'
        '<div class="h" style="font-size:88px;margin-top:34px">Martes 8: <span class="hl">sin novedad, doctor.</span></div>'
        '<div class="note" style="margin-top:56px">El reporte llegó igual.</div>', folio=(3, M)),
 lamina("Folio 4 · Miércoles 9", '<div class="h" style="font-size:88px;margin-top:50px">Miércoles 9: arrancas sabiendo <span class="hl">qué se movió y qué no.</span></div>'
        '<div class="p" style="font-size:52px"><b style="font-weight:900;color:#1d4ed8">Todos los días,</b> haya o no novedades.</div>', folio=(4, M)),
 cierre("Folio 5 · Cierre", '¿Revisaste algo en el puente? <span class="hl">Sí o no.</span>', folio=(M, M), frase_size=84,
        captura="17_actuaciones.jpg"),
]

# ---------- 4. Traductor de la Rama ep. 2 (reel 1080x1920) ----------
def tarjeta(n, frase, dice, entiendes):
    return A(lamina(f"Traducción {n} de 3",
        f'<div class="h" style="font-size:100px;margin-top:0">{frase}</div>'
        f'<div class="lbl" style="margin-top:70px">Lo que dice</div><div class="p" style="margin-top:14px;font-size:60px">{dice}</div>'
        f'<div class="lbl" style="margin-top:70px">Lo que entiendes</div><div class="note" style="font-size:66px;margin-top:20px">{entiendes}</div>',
        tall=True))
TRADUCTOR = [
 (3200, A(portada("Traductor de la Rama", 'Lo que dice la Rama <span class="hl">vs. lo que entiendes</span>', size=120, sello="EP. 2", tall=True))),
 (4000, tarjeta(1, "AGRÉGUESE AL EXPEDIENTE", "El documento quedó incorporado al proceso.", "«¿Y qué decidió?… Nada todavía.»")),
 (4000, tarjeta(2, "PÓNGASE EN CONOCIMIENTO", "El despacho les informa algo a las partes.", "«¿Tengo que contestar? ¿Desde cuándo?»")),
 (3600, tarjeta(3, "ESTESE A LO RESUELTO", "Remítase a lo que el juez ya decidió.", "«Ya te dije que no.»")),
 (3400, A(lamina("El reporte", '<div class="h" style="font-size:96px;margin-top:80px">El reporte de JustiBot te dice <span class="hl">cada día</span> qué actuación salió y en qué fecha.</div>'
        '<div class="note" style="font-size:56px;margin-top:80px">La traducción… sigue siendo tuya.</div>', tall=True))),
 (4000, A(cierre("Cierre", '¿Qué frase de la Rama traducimos en el <span class="hl">ep. 3?</span>', sello="", tall=True, frase_size=110))),
]

# ---------- 5. Reto del sábado #3 (reel 1080x1920) ----------
def cuenta(n):
    return lamina("Reto del sábado · #3", '<div class="h" style="font-size:96px;margin-top:80px">Piénsalo 3 segundos…</div>'
                  f'<div class="big" style="font-size:560px;margin-top:60px;text-align:center">{n}</div>', tall=True)
RETO = [
 (4200, A(portada("Reto del sábado · #3", 'Te notifican por estado el <span class="hl">miércoles 16 de diciembre.</span>',
                  sub='<b style="font-weight:900;font-size:70px;color:#1d4ed8">Término: 3 días. ¿Cuándo vence?</b>', size=116, sello="RETO #3", tall=True))),
 (1000, cuenta(3)), (1000, cuenta(2)), (1000, cuenta(1)),
 (3000, A(lamina("La cuenta", '<div class="h" style="font-size:96px;margin-top:60px">Los días que <span class="hl">sí cuentan</span></div>'
        '<div class="row a" style="margin-top:60px"><div class="d" style="font-size:58px;min-width:420px">Jueves 17</div><div class="t" style="font-size:84px">→ día 1</div></div>'
        '<div class="row a"><div class="d" style="font-size:58px;min-width:420px">Viernes 18</div><div class="t" style="font-size:84px">→ día 2</div></div>', tall=True))),
 (3400, A(lamina("Lo que no cuenta", '<div class="h" style="font-size:96px;margin-top:60px">20 de diciembre a 10 de enero: <span class="hl">vacancia.</span></div>'
        '<div class="note" style="font-size:60px;margin-top:80px">Lunes 11: festivo de Reyes.</div>', tall=True))),
 (3800, A(lamina("Respuesta", '<div class="h" style="font-size:110px;margin-top:60px">Vence el <span class="hl">martes 12 de enero de 2027.</span></div>'
        '<div class="note" style="font-size:54px;margin-top:80px">Con 5 días: jueves 14 de enero.</div>', sello="RESUELTO", tall=True))),
 (4200, A(cierre("Cierre", '¿Acertaste? <span class="hl">Sí o no.</span>',
        sub="La calculadora de términos de JustiBot cuenta días hábiles con festivos y vacancia.", sello="", tall=True, frase_size=120, sub_size=54))),
]

if __name__ == "__main__":
    what = sys.argv[1:] or ["cual", "objecion", "sinnovedad", "traductor", "reto"]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "cual" in what: shoot(b, "cual_es_cual", CUAL)
        if "objecion" in what: shoot(b, "objecion_ep3", OBJECION)
        if "sinnovedad" in what: shoot(b, "sin_novedad_ep3", SINNOVEDAD)
        if "traductor" in what: render_reel(b, "traductor_rama_ep2", TRADUCTOR)
        if "reto" in what: render_reel(b, "reto_cuando_vence_3", RETO)
        b.close()
    print("listo")
