"""Semana del lunes 30-nov al domingo 6-dic de 2026 (diseñador, domingo 29-nov).
No había piezas «diseñadas» ni videos del robot listos: el diseñador completa la semana con carruseles ligeros
(sin datos jurídicos nuevos; solo funciones confirmadas en marca.md y fechas del plan de diciembre) y 3 historias.
Son carruseles, no reels de marca: no necesitan narración (la voz se hace en el PC de Carol).
Uso: python3 semana_2026-11-30.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import HEAD, page, CTA, shot_slides, OUT
from playwright.sync_api import sync_playwright

MONO = "font-family:'IBM Plex Mono',monospace;font-weight:500"
FOOT = '<div class="foot">DESLIZA →</div>'

def portada(eyebrow, titulo, size=104, extra=""):
    return page("glow", f'<div class="eyebrow">{eyebrow}</div><div class="rule"></div>'
                f'<div class="h1" style="font-size:{size}px">{titulo}</div>{extra}') + FOOT

def lamina(cls, eyebrow, inner):
    return page(cls, f'<div class="eyebrow">{eyebrow}</div><div class="rule"></div>{inner}')

# ---------- 1. Lunes 30 · 12:15 p. m.: Objeción ep. 2 «¿Y sirve para SAMAI?» ----------
COMENT = ('<div class="box" style="border-radius:28px;margin-top:10px">'
          '<div style="display:flex;align-items:center;gap:22px;margin-bottom:26px">'
          '<div style="width:64px;height:64px;border-radius:50%;background:var(--line)"></div>'
          f'<div style="{MONO};font-size:28px;color:var(--mute);letter-spacing:.08em">Comentario</div></div>'
          '<div style="font-weight:700;font-size:62px;line-height:1.2">¿Y eso sirve para SAMAI, o solo para la Rama?</div></div>')
SELLO = (f'<div style="align-self:flex-start;margin-top:56px;border:6px solid var(--acc);color:var(--acc);{MONO};'
         'font-size:54px;letter-spacing:.22em;padding:14px 32px;transform:rotate(-4deg)">OBJECIÓN #2</div>')
OBJECION2 = [
 page("glow", '<div class="eyebrow">Objeción · ep. 2</div><div class="rule"></div>' + COMENT + SELLO) + FOOT,
 lamina("glow-tr", "Respuesta", '<div class="h1" style="font-size:150px">Sí. <span class="b">SAMAI también.</span></div>'
        '<div class="body2">El sistema del Consejo de Estado y de lo contencioso administrativo.</div>'),
 lamina("flat", "Dónde revisa JustiBot", '<ul class="list"><li>Rama Judicial</li><li>SAMAI (Consejo de Estado)</li><li>SIUGJ</li>'
        '<li>Contraloría</li><li>SIC, Supersociedades, Supersalud y Superfinanciera <span style="color:var(--mute)">(con el complemento de superintendencias)</span></li></ul>'),
 lamina("glow", "Un solo reporte", '<div class="h2" style="font-size:80px">Todos tus procesos, de todos esos portales, en <span class="b">un correo al día.</span></div>'
        '<div class="body2">Haya o no novedades. Sin cobrar por radicado.</div>'),
 page("flat", CTA("¿En qué portal llevas más procesos?", "Respóndelo con una palabra en los comentarios.")),
]

# ---------- 2. Martes 1 · 12:15 p. m.: Sin novedad, doctor ep. 2 «El día que sí hubo novedad» ----------
def correo(asunto, cuerpo):
    return ('<div class="box" style="border-radius:24px">'
            f'<div style="{MONO};font-size:28px;color:var(--mute);letter-spacing:.06em">Bandeja de entrada · 7:00 a. m.</div>'
            f'<div style="font-weight:700;font-size:44px;margin-top:18px">{asunto}</div>{cuerpo}</div>')
def nov(fecha, desc):
    return ('<div style="border-left:6px solid var(--acc);padding:6px 0 6px 26px;margin-top:34px">'
            f'<div style="{MONO};font-size:30px;color:var(--soft)">{fecha}</div>'
            f'<div style="font-weight:600;font-size:44px;margin-top:8px">{desc}</div></div>')
SINNOVEDAD2 = [
 portada("Sin novedad, doctor · ep. 2", 'El día que <span class="b">sí hubo novedad.</span>', 128),
 lamina("glow-tr", "Lunes, martes, miércoles…", correo("Reporte del día", '<div style="font-weight:600;font-size:54px;line-height:1.3;margin-top:30px">'
        'Cuarenta procesos revisados. <span class="b">Sin novedad, doctor.</span></div>')),
 lamina("glow-tr", "Y un viernes…", correo("Reporte del día · 2 novedades",
        nov("27-nov-2026", "Auto que fija fecha de audiencia") + nov("27-nov-2026", "Fijación en estado")
        + '<div style="font-weight:500;font-size:40px;color:var(--ink2);margin-top:34px">Los otros 38: sin novedad.</div>')),
 lamina("glow", "Lo que trae", '<div class="h2" style="font-size:80px">La <span class="b">fecha y la descripción</span> de cada actuación.</div>'
        '<div class="body2">El auto lo lees tú, en el expediente. El aviso de que salió, ya lo tienes en el correo.</div>'
        '<div class="src">Ejemplo ficticio: sin radicados, partes ni juzgados reales.</div>'),
 page("flat", CTA("¿Qué novedad esperas esta semana?", "Cuéntanos en una palabra.")),
]

# ---------- 3. Miércoles 2 · 12:15 p. m.: Frases de diciembre del litigante (humor) ----------
def frase(n, txt, sub):
    return lamina("glow-tr" if n % 2 else "flat", f"0{n} / 04",
                  f'<div class="h1" style="font-size:96px">«{txt}»</div><div class="body2 b" style="font-weight:700">{sub}</div>')
FRASES = [
 portada("Diciembre en el litigio", '4 frases que <span class="b">todo litigante</span> dice en diciembre.', 112),
 frase(1, "Eso sale antes de vacancia.", "Dicho con más fe que certeza."),
 frase(2, "Lo radico mañana.", "Mañana es 18 de diciembre."),
 frase(3, "Doctor, ¿y lo mío para cuándo?", "«Para enero, doctor. Para enero.»"),
 frase(4, "En vacancia no abro el correo.", "Lo abre el 21. Y el 22. Y el 23."),
 page("flat", CTA("¿Cuál has dicho tú? 1, 2, 3 o 4.", "Y si abres el correo en vacancia, que sea para leer un solo reporte.")),
]

# ---------- 4. Jueves 3 · 12:15 p. m.: 4 cosas que hace JustiBot además del reporte ----------
def funcion(n, nombre, txt):
    return lamina("glow-tr" if n % 2 else "flat", f"0{n} / 04",
                  f'<div class="term" style="font-size:118px;line-height:1">{nombre}</div><div class="body">{txt}</div>')
CUATRO = [
 portada("JustiBot por dentro", '4 cosas que hace JustiBot <span class="b">además del reporte.</span>', 108),
 funcion(1, "Calculadora de términos", "Cuenta en días hábiles, con festivos y vacancia. El 8 de diciembre incluido."),
 funcion(2, "Tu día", "Una pantalla para arrancar la jornada dentro de JustiBot."),
 funcion(3, "Importar desde Excel", "¿Llevas tus procesos en una hoja de Excel? Los importas desde ahí."),
 funcion(4, "Filtros y etiquetas", "Organiza tus procesos a tu manera."),
 page("flat", CTA("¿Cuál no sabías que existía? 1, 2, 3 o 4.", "Pruébalas con 1 mes gratis en el plan Starter.")),
]

# ---------- 5. Viernes 4 · 12:15 p. m.: JustiBot en vacancia, lo que sí y lo que no ----------
def sino(ok, txt):
    mark = '<span class="b">Sí</span>' if ok else '<span style="color:var(--mute)">No</span>'
    return (f'<div style="display:flex;gap:30px;align-items:baseline;margin-top:40px"><div class="h2" style="font-size:64px;min-width:110px">{mark}</div>'
            f'<div style="font-weight:600;font-size:46px;line-height:1.3;color:var(--ink2)">{txt}</div></div>')
VACANCIA_SINO = [
 portada("Vacancia judicial · 20 dic a 10 ene", 'JustiBot en vacancia: <span class="b">lo que sí</span> y lo que no.', 112),
 lamina("glow-tr", "Lo que sí", sino(True, "El reporte sigue llegando todos los días, haya o no novedades.")
        + sino(True, "La calculadora de términos descuenta los días de vacancia y los festivos.")),
 lamina("flat", "Lo que no", sino(False, "No radica memoriales por ti.")
        + sino(False, "No notifica: la notificación la hace el despacho.")
        + sino(False, "No vigila procesos con reserva legal.")),
 lamina("glow", "Antes del viernes 18", '<div class="h2" style="font-size:78px">Último día hábil antes de la vacancia: <span class="b">viernes 18 de diciembre.</span></div>'
        '<div class="body2">Los despachos vuelven el martes 12 de enero (el lunes 11 es festivo de Reyes).</div>'
        '<div class="src">Vacancia: art. 146, Ley 270 de 1996</div>'),
 page("flat", CTA("¿Trabajas en vacancia? Sí o no.", "Tu reporte llega igual, todos los días.")),
]

# ---------- 6. Sábado 5 · 11:00 a. m.: Este o ese, versión diciembre (humor) ----------
def eo(n, a, b):
    return lamina("glow-tr" if n % 2 else "flat", f"0{n} / 04",
                  f'<div class="h1" style="font-size:112px">{a}</div><div class="h2" style="font-size:56px;color:var(--mute);margin:34px 0">o</div>'
                  f'<div class="h1 b" style="font-size:112px">{b}</div>')
ESTEOESE = [
 portada("Este o ese · versión diciembre", 'Elige rápido, <span class="b">sin pensarlo.</span>', 128),
 eo(1, "Novena", "audiencia virtual"),
 eo(2, "Natilla", "memorial"),
 eo(3, "Buñuelo", "estado del día"),
 eo(4, "Vacancia sin portátil", "con portátil"),
 page("flat", CTA("Dinos tus 4 respuestas: A o B.", "Nosotros escogemos el reporte en el correo, sin abrir portales.")),
]

# ---------- 7. Domingo 6 · 6:30 p. m.: La semana del puente ----------
def dia(nombre, txt, hi=False):
    col = "var(--acc)" if hi else "var(--ink)"
    return (f'<div style="margin-top:44px"><div style="{MONO};font-size:32px;letter-spacing:.14em;color:var(--soft)">{nombre}</div>'
            f'<div class="h2" style="font-size:62px;margin-top:10px;color:{col}">{txt}</div></div>')
PUENTE = [
 portada("Domingo 6 de diciembre", 'La semana del puente, <span class="b">día por día.</span>', 120),
 lamina("glow-tr", "Lunes 7", '<div class="h1" style="font-size:118px">Noche de velitas…</div>'
        '<div class="h2 b" style="font-size:80px;margin-top:40px">y sí es día hábil.</div><div class="body2">Los términos corren normal.</div>'),
 lamina("flat", "Martes 8", '<div class="h1" style="font-size:118px">Festivo.</div>'
        '<div class="body2">Inmaculada Concepción. No se traslada y no cuenta en tus términos de días.</div>'),
 lamina("glow-tr", "Miércoles 9", '<div class="h1" style="font-size:104px">¿Qué salió el lunes?</div>'
        '<div class="body2">Tu reporte del día ya te lo dijo. Sin abrir un portal.</div>'),
 page("flat", CTA("¿Trabajas el lunes 7? Sí o no.", "El reporte llega todos los días, también en semana de puente.")),
]

# ---------- Historias 1080x1920 (250 px libres arriba, ~400 px abajo para el sticker) ----------
def historia(eyebrow, titulo, sub, nota, size=112):
    return (f'<div class="page glow" style="padding:250px 96px 420px;justify-content:center">'
            f'<div class="eyebrow">{eyebrow}</div><div class="rule"></div>'
            f'<div class="h1" style="font-size:{size}px">{titulo}</div><div class="body2">{sub}</div>'
            f'<div class="h2" style="font-size:52px;margin-top:70px;color:var(--soft)">{nota}</div></div>')
HISTORIAS = [
 historia("Encuesta · diciembre", '¿Trabajas en <span class="b">vacancia?</span>', "Del 20 de diciembre al 10 de enero.", "Responde aquí"),
 historia("Cuenta regresiva", 'Faltan <span class="b">2 semanas</span> para el último día hábil.', "Viernes 18 de diciembre. Después, vacancia.", "Revisa tus términos"),
 historia("Semana del puente", 'El lunes 7 <span class="b">sí es hábil.</span> El martes 8 es festivo.', "Cuenta bien tus términos esta semana.", "Nuevo carrusel"),
]

def shot_stories(b, name, slides):
    d = OUT / name; d.mkdir(parents=True, exist_ok=True)
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); files = []
    for i, s in enumerate(slides, 1):
        hf = d / f"_{i}.html"; hf.write_text(HEAD.replace("var(--w)", "1080px").replace("var(--h)", "1920px") + s + "</body></html>")
        pg.goto(hf.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        f = d / f"{name}_{i}.png"; pg.screenshot(path=str(f)); files.append(f); hf.unlink()
    pg.close(); return files

CARRUSELES = {"objecion_ep2_samai": OBJECION2, "sin_novedad_ep2": SINNOVEDAD2, "frases_diciembre": FRASES,
              "cuatro_funciones": CUATRO, "vacancia_si_no": VACANCIA_SINO, "este_o_ese_diciembre": ESTEOESE,
              "semana_del_puente": PUENTE}

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        for k, v in CARRUSELES.items():
            shot_slides(b, k, v)
        shot_stories(b, "historias_semana_30nov", HISTORIAS)
        b.close()
    print("done")
