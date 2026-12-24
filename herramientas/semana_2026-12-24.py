"""Diseños del jueves 24-dic-2026 (diseñador). ESTILO EXPEDIENTE. Textos de los guiones aprobados:
  cuota       · mar 29-dic · ¿Cuánto sube la cuota de alimentos en 2027? (carrusel 5 + reel TikTok con voz)
  calendario  · jue 31-dic · Calendario judicial 2027: los 19 festivos (carrusel 7 + reel TikTok con voz)
  tutelas     · jue 7-ene  · Más de 780.000 tutelas en 8 meses (carrusel 7 + video TikTok con música)
  ultima      · jue 14-ene · Referidos: última oportunidad (post 1 + reel TikTok con música)
  divorcio    · lun 11-ene · Divorcio por la sola voluntad (reel con voz)
  volvieron   · mar 12-ene · Referidos: volvieron los juzgados (reel con voz)
Uso: python3 semana_2026-12-24.py [nombres]   ·  «prueba» saca un cuadro final por escena de cada reel.
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, concepto, cierre, shoot, render_reel, LOGO
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')
def H(t, s=104, mt=60): return f'<div class="h" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def P(t, s=50, mt=50): return f'<div class="p" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def N(t, s=50, mt=60): return f'<div class="note" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def S(t, s=34, mt=30): return f'<div class="small" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def BIG(t, s=200, mt=50): return f'<div class="big" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def hl(t): return f'<span class="hl">{t}</span>'
def rows(items, d=32, t=40, dmin=210, pad=16):
    return '<div style="margin-top:30px">' + "".join(
        f'<div class="row" style="padding:{pad}px 0"><div class="d" style="font-size:{d}px;min-width:{dmin}px">{a}</div>'
        f'<div class="t" style="font-size:{t}px">{b}</div></div>' for a, b in items) + '</div>'

# ---------------- Cuota de alimentos 2027 ----------------
M = 5
CUOTA = [
 portada("Alimentos", f'El 1 de enero sube la cuota de alimentos. {hl("¿Cuánto?")}', folio=(1, M), size=118),
 lamina("Folio 2 · Salario mínimo", H(f'¿Dice {hl("salario mínimo?")}', 110, 50) + P("Sube 10,1 % en 2027.", 64, 60)
        + N("Ejemplo: <b>$500.000 → $550.500</b>", 58, 80), folio=(2, M)),
 lamina("Folio 3 · Sin fórmula", H("¿No dice nada?", 110, 50) + P("Sube con el", 60, 50) + BIG("IPC", 260, 10)
        + S("Código de la Infancia y la Adolescencia, art. 129", 36, 40), folio=(3, M)),
 lamina("Folio 4 · Otra fórmula", H("¿Dice otra fórmula?", 104, 50) + H(hl("Manda esa."), 130, 50)
        + N("La fija el juez o la acuerdan las partes.", 52, 80), folio=(4, M)),
 cierre("Folio 5 · Cierre", f'¿Tu caso: {hl("mínimo, IPC u otra?")}', folio=(M, M), frase_size=92, sub="Guárdalo: enero es el mes de esa pregunta."),
]
CUOTA_TT = [
 (4200, A(portada("Alimentos", f'El 1 de enero sube la cuota de alimentos. {hl("¿Cuánto?")}', sub="Depende de una línea.", sello="", size=128, tall=True))),
 (4600, A(lamina("Salario mínimo", H(f'¿Dice {hl("salario mínimo?")}', 120, 0) + P("Sube 10,1 % en 2027.", 72, 60) + N("Ejemplo: <b>$500.000 → $550.500</b>", 60, 80), tall=True))),
 (4600, A(lamina("Sin fórmula", H("¿No dice nada?", 120, 0) + P("Sube con el", 66, 50) + BIG("IPC", 300, 10) + S("Código de la Infancia y la Adolescencia, art. 129", 40, 40), tall=True))),
 (3800, A(lamina("Otra fórmula", H("¿Dice otra fórmula?", 116, 0) + H(hl("Manda esa."), 150, 50) + N("La fija el juez o la acuerdan las partes.", 56, 80), tall=True))),
 (3600, A(cierre("Cierre", f'¿Tu caso: {hl("mínimo, IPC u otra?")}', sello="", tall=True, frase_size=108))),
]

# ---------------- Calendario judicial 2027 ----------------
M = 7
T1 = [("Vie 1 ene", "Año Nuevo"), ("Lun 11 ene", "Reyes"), ("Lun 22 mar", "San José"), ("Jue 25 mar", "Jueves Santo"), ("Vie 26 mar", "Viernes Santo")]
T2 = [("Sáb 1 may", "Día del Trabajo"), ("Lun 10 may", "Ascensión"), ("Lun 31 may", "Corpus Christi"), ("Lun 7 jun", "Sagrado Corazón")]
T3 = [("Lun 5 jul", "San Pedro y San Pablo"), ("Lun 12 jul", hl("Virgen de Chiquinquirá (NUEVO)")), ("Mar 20 jul", "Independencia"),
      ("Sáb 7 ago", "Batalla de Boyacá"), ("Lun 16 ago", "Asunción")]
T4 = [("Lun 18 oct", "Diversidad Étnica y Cultural"), ("Lun 1 nov", "Todos los Santos"), ("Lun 15 nov", "Independencia de Cartagena"),
      ("Mié 8 dic", "Inmaculada Concepción"), ("Sáb 25 dic", "Navidad")]
CAL = [
 portada("Calendario 2027", f'2027 trae {hl("19 festivos.")} ¿Ya tienes el nuevo en tus términos?', folio=(1, M), size=108),
 lamina("Folio 2 · Enero a marzo", rows(T1, d=36, t=48, dmin=250, pad=26) + N("Los despachos vuelven de vacancia el <b>martes 12 de enero</b>.", 44, 50), folio=(2, M)),
 lamina("Folio 3 · Abril a junio", rows(T2, d=36, t=50, dmin=250, pad=34) + N("Abril: ninguno.", 54, 60), folio=(3, M)),
 lamina("Folio 4 · Julio a septiembre", rows(T3, d=36, t=44, dmin=250, pad=24) + N("Julio: <b>3 festivos.</b>", 50, 50), folio=(4, M)),
 lamina("Folio 5 · Octubre a diciembre", rows(T4, d=36, t=44, dmin=250, pad=30), folio=(5, M)),
 lamina("Folio 6 · El nuevo", H(f'Ley 2578 de 2026, {hl("art. 6.")}', 84, 40)
        + P("El 9 de julio es festivo nacional. En 2027 cae viernes y el descanso pasa al <b>lunes 12 de julio</b>.", 44, 36)
        + N("En los términos de días, los festivos no se cuentan (CGP, art. 118).", 40, 50), folio=(6, M)),
 cierre("Folio 7 · Cierre", f'Guárdalo y mándaselo a tu colega. {hl("¿Qué puente ya apartaste?")}', folio=(M, M), frase_size=74),
]
def calt(k, items, extra="", t=50, d=40, dmin=290, pad=26):
    return A(lamina(k, rows(items, d=d, t=t, dmin=dmin, pad=pad) + extra, tall=True))
CAL_TT = [
 (4200, A(portada("Calendario 2027", f'2027 trae {hl("19 festivos.")} ¿Ya tienes el nuevo?', sello="", size=128, tall=True))),
 (5200, calt("Enero a marzo · 5", T1, N("Vuelven de vacancia el <b>martes 12 de enero</b>.", 48, 50), t=46)),
 (3800, calt("Abril a junio · 4", T2, N("Abril: ninguno.", 56, 60))),
 (4200, calt("Julio · 3", T3[:3], N("Julio: <b>5, 12 y 20.</b>", 56, 60), t=46)),
 (3800, A(lamina("El nuevo", '<div class="big" style="font-size:300px;margin-top:0">12 jul</div>' + H(f'{hl("Virgen de Chiquinquirá")}', 100, 40)
        + S("Ley 2578 de 2026, art. 6: el 9 de julio pasa al lunes.", 40, 50), tall=True))),
 (5000, calt("Agosto · 2 · Octubre a diciembre · 5", T3[3:] + T4, t=40, d=34, dmin=250, pad=20)),
 (3600, A(cierre("Cierre", f'Guárdalo. {hl("¿Qué puente ya apartaste?")}', sello="", tall=True, frase_size=104))),
]

# ---------------- Tutelas en 2026 ----------------
M = 7
TUTELAS = [
 portada("Tutela", f'Más de {hl("780.000 tutelas")} en 8 meses', sub="Enero a agosto de 2026", folio=(1, M), size=120),
 lamina("Folio 2 · Ritmo", H("Unas", 90, 40) + BIG("3.200", 260, 10) + H("al día", 90, 10)
        + N("Domingos y festivos incluidos en la cuenta", 44, 60), folio=(2, M)),
 lamina("Folio 3 · Por qué", H(f'Casi {hl("la mitad:")} derecho de petición', 104, 50) + P("La respuesta que no llegó.", 60, 60), folio=(3, M)),
 concepto("Folio 4 · Contra quién", "NUEVA EPS", "La entidad con más tutelas: <b>más de 1 de cada 10</b>", folio=(4, M), big_size=170),
 lamina("Folio 5 · Contra quién", H(f'Segundo lugar: {hl("tránsito y movilidad")}', 100, 50) + P("Cerca de 1 de cada 10", 60, 60), folio=(5, M)),
 lamina("Folio 6 · Dato curioso", H(f'Los propios {hl("juzgados:")}', 100, 50) + BIG("5,3 %", 240, 30) + N("1 de cada 20 tutelas", 52, 50), folio=(6, M)),
 cierre("Folio 7 · Cierre", f'¿Cuántas tutelas {hl("radicaste en 2026?")}', folio=(M, M), frase_size=84,
        sub='<span style="font-size:26px;color:#64748b">Fuente: cifras de la Corte Constitucional citadas por Vanguardia, Blu Radio, Minuto60 y El Frente</span>'),
]

# ---------------- Referidos: última oportunidad ----------------
ULTIMA = [lamina("Expediente · Referidos",
   H(f'Mañana es el {hl("último día")} para registrarse con código.', 80, 26)
   + P("Quien entre hasta el 15 de enero prueba cualquier plan gratis hasta el 31, con todo incluido.", 40, 30)
   + N("Los juzgados ya volvieron: pruébalo con los despachos abiertos.", 38, 34)
   + '<div class="stamp" style="position:relative!important;display:inline-block;right:auto;bottom:auto;margin:44px 0 0 330px;font-size:42px;border-width:7px">ÚLTIMO DÍA: 15 ENE</div>'
   + f'<div style="position:absolute;left:80px;right:80px;bottom:40px;display:flex;align-items:center;gap:26px"><img src="{LOGO}" style="width:170px;filter:invert(1) brightness(.2)">'
     '<span class="cta" style="font-size:30px;padding:22px 34px;margin-top:0">Pruébalo gratis · www.justibot.com.co</span></div>',
  ) + '<div class="clip"></div>']
ULTIMA_TT = [
 (4200, A(portada("Referidos", f'Mañana es el {hl("último día")} para registrarse con código.', sello="", size=120, tall=True))),
 (4600, A(lamina("Hasta el 15 de enero", H("Prueba cualquier plan gratis", 100, 0) + BIG("hasta el 31", 190, 40) + P("Con todo incluido.", 64, 50), tall=True))),
 (3800, A(lamina("Ya volvieron", N("Los juzgados ya volvieron: pruébalo con los despachos abiertos.", 64, 0), tall=True))),
 (4200, A(cierre("Cierre", f'¿Ya le avisaste? {hl("Sí o no.")}', sello="ÚLTIMO DÍA: 15 ENE", tall=True, frase_size=112))),
]

# ---------------- Divorcio por la sola voluntad (reel con voz) ----------------
DIVORCIO = [
 (4400, A(portada("Familia", f'Para divorciarse {hl("basta con que uno quiera")}', sub="Desde diciembre de 2024.", sello="", size=128, tall=True))),
 (4000, A(lamina("Causal 10", BIG("Causal 10", 220, 0) + H(f'La sola voluntad de {hl("cualquiera de los cónyuges")}', 84, 50)
        + S("Ley 2442 de 2024 · No hay que probar culpa.", 40, 50), tall=True))),
 (5600, A(lamina("La demanda", H(f'La demanda va con {hl("una propuesta")}', 110, 0)
        + N("Alimentos · liquidación de la sociedad conyugal · si hay hijos, custodia y visitas", 52, 70), tall=True))),
 (4600, A(lamina("El otro cónyuge", H(f'No puede oponerse {hl("al divorcio.")}', 116, 0) + P("Solo a la propuesta, y proponiendo otra.", 64, 60), tall=True))),
 (4400, A(lamina("¿Y en notaría?", H("¿Y en notaría?", 116, 0) + H(f'Solo si {hl("los dos se ponen de acuerdo")}', 96, 50) + S("Causal 9", 48, 50), tall=True))),
 (3800, A(cierre("Cierre", f'¿Ya llevaste un divorcio por causal 10? {hl("Sí o no.")}', sello="", tall=True, frase_size=96))),
]

# ---------------- Referidos: volvieron los juzgados (reel con voz) ----------------
VOLVIERON = [
 (4000, A(portada("12 de enero", hl("Volvieron los juzgados."), sub="Y tu reporte vuelve a tener qué contar.", sello="", size=150, tall=True))),
 (4400, A(lamina("Vacancia", H('<span style="white-space:nowrap">20-dic a 10-ene</span>', 104, 0) + N("«Sin novedad, doctor»", 80, 80), tall=True))),
 (5400, A(lamina("Reporte del día · ejemplo ficticio",
        '<div class="row"><div class="d" style="font-size:40px;min-width:280px">Proceso A</div><div class="t" style="font-size:54px">Sin novedad</div></div>'
        f'<div class="row"><div class="d" style="font-size:40px;min-width:280px">Proceso B</div><div class="t" style="font-size:54px">{hl("Una novedad")}</div></div>'
        '<div class="row"><div class="d" style="font-size:40px;min-width:280px">Proceso C</div><div class="t" style="font-size:54px">Sin novedad</div></div>'
        + N("Fecha y descripción de cada actuación.", 58, 80), tall=True))),
 (4600, A(lamina("¿Estás en prueba?", H("Tu prueba va", 100, 0) + BIG("hasta el 31 de enero", 170, 30), tall=True))),
 (3600, A(lamina("Tus procesos", H(f'Carga tus procesos o {hl("importa tu Excel.")}', 116, 0), tall=True))),
 (3600, A(cierre("Cierre", f'¿Cuántos procesos revisas hoy? {hl("Un número.")}', sello="", tall=True, frase_size=104))),
]

REELS = {"cuotatt": ("cuota_alimentos_2027_tiktok", CUOTA_TT), "caltt": ("calendario_2027_tiktok", CAL_TT),
         "ultimatt": ("ultima_oportunidad_tiktok", ULTIMA_TT), "divorcio": ("divorcio_sola_voluntad", DIVORCIO),
         "volvieron": ("volvieron_los_juzgados", VOLVIERON)}
if __name__ == "__main__":
    what = sys.argv[1:] or ["cuota", "calendario", "tutelas", "ultima", *REELS]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "prueba" in what:
            from estilo_expediente import HEAD, OUT, ANIM_JS
            for k, (n, sc) in REELS.items():
                pg = b.new_page(viewport={"width": 1080, "height": 1920})
                for i, (_, h) in enumerate(sc, 1):
                    f = OUT / f"_p_{k}.html"; f.parent.mkdir(exist_ok=True); f.write_text(HEAD(1080, 1920) + h + f"<script>{ANIM_JS}</script></body></html>")
                    pg.goto(f.as_uri()); pg.wait_for_timeout(300); pg.evaluate("setT(9000)"); pg.screenshot(path=str(OUT / f"p_{k}_{i}.png"))
                pg.close()
        if "cuota" in what: shoot(b, "cuota_alimentos_2027", CUOTA)
        if "calendario" in what: shoot(b, "calendario_2027", CAL)
        if "tutelas" in what: shoot(b, "tutelas_2026", TUTELAS)
        if "ultima" in what: shoot(b, "ultima_oportunidad", ULTIMA)
        for k in REELS:
            if k in what: render_reel(b, *REELS[k])
        b.close()
    print("listo", what)
