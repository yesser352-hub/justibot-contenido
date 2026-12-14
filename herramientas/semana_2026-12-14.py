"""Semana del 14 al 24 de diciembre de 2026 (diseñador, lunes 14-dic, a pedido de Carol). ESTILO EXPEDIENTE.
Textos tomados tal cual de los guiones aprobados (guiones/piezas/...):
  1. Lun 14 · Te notifican entre el 14 y el 18 de diciembre: ¿cuándo vence? (carrusel 7 + video TikTok)
  2. Jue 17 · Traductor de la Rama ep. 3 (carrusel 6 + video TikTok; la voz se pone en el PC de Carol)
  3. Sáb 19 · Vacaciones con el portátil (reel ligero ~20 s, texto y música)
  4. Jue 24 · Sin novedad, doctor ep. 4: el parte en vacancia (carrusel 5 + video TikTok)
Uso: python3 semana_2026-12-14.py [tabla traductor portatil sinnovedad]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, concepto, cierre, shoot, render_reel
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')

def filas(items, dsize=34, tsize=46, dmin=300):
    items = [(d, t.replace('<span class="hl">', '<span class="hl" style="white-space:nowrap">')) for d, t in items]
    return "".join(f'<div class="row"><div class="d" style="font-size:{dsize}px;min-width:{dmin}px">{d}</div>'
                   f'<div class="t" style="font-size:{tsize}px">{t}</div></div>' for d, t in items)

# ---------- 1. Tabla de vencimientos (lun 14) ----------
M = 7
TABLA = [
 portada("Vacancia", 'Te notifican entre el 14 y el 18 de diciembre. <span class="hl">¿Cuándo vence?</span>', folio=(1, M), size=100),
 lamina("Folio 2 · La regla",
        '<div class="h" style="font-size:84px">El término corre <span class="hl">desde el día siguiente</span> a la notificación.</div>'
        '<div class="note" style="font-size:52px;margin-top:70px">Vacancia y festivos <b>no cuentan.</b></div>'
        '<div class="lbl" style="margin-top:60px">CGP, art. 118</div>', folio=(2, M)),
 lamina("Folio 3 · El calendario",
        '<div style="margin-top:40px">' + filas([
            ("Viernes 18", "Último día hábil"),
            ("20-dic a 10-ene", '<span class="hl">Vacancia</span>'),
            ("Lunes 11-ene", "Festivo"),
            ("Martes 12-ene", "Vuelven los despachos")], dsize=34, tsize=50, dmin=340) + '</div>', folio=(3, M)),
 lamina("Folio 4 · Antes de la vacancia",
        '<div class="lbl" style="margin-top:30px">Notificado por estado → vence</div>'
        '<div style="margin-top:20px">' + filas([
            ("Lunes 14", '<span style="white-space:nowrap">vence <span class="hl">jueves 17</span></span>'),
            ("Martes 15", '<span style="white-space:nowrap">vence <span class="hl">viernes 18</span></span>')], dsize=40, tsize=54, dmin=260) + '</div>'
        '<div class="p" style="margin-top:60px">Término de 3 días hábiles.</div>', folio=(4, M)),
 lamina("Folio 5 · La vacancia en el medio",
        '<div class="lbl" style="margin-top:20px">Notificado por estado → vence</div>'
        '<div style="margin-top:10px">' + filas([
            ("Miércoles 16", 'vence <span class="hl">martes 12 de enero</span>'),
            ("Jueves 17", '<span class="hl">miércoles 13</span>'),
            ("Viernes 18", '<span class="hl">jueves 14</span>')], dsize=38, tsize=54, dmin=320) + '</div>'
        '<div class="note" style="font-size:38px">El 16, el 17 y el 18 se notifica igual… <b>pero vence en enero.</b></div>', folio=(5, M)),
 lamina("Folio 6 · Ojo",
        '<div class="big" style="font-size:180px;margin-top:40px">Ojo</div>'
        '<div class="h" style="font-size:72px;margin-top:30px">Ejemplo con un término de <span class="hl">3 días hábiles</span> del CGP.</div>'
        '<div class="p">Cada término depende de su norma (penal y tutela tienen reglas propias).</div>', folio=(6, M)),
 cierre("Folio 7 · Cierre", 'La calculadora de términos de JustiBot cuenta días hábiles <span class="hl">con festivos y vacancia.</span>',
        sub='Guárdalo y mándaselo a tu colega.'
            '<div style="font-weight:900;color:#1d4ed8;margin-top:18px">¿Te notifican esa semana? Sí o no.</div>',
        folio=(M, M), frase_size=60),
]

# ---------- 2. Traductor de la Rama ep. 3 (jue 17) ----------
M = 6
def traduccion(kicker, frase, entiendes, es, pie, folio):
    return lamina(kicker,
        f'<div class="h" style="font-size:80px;margin-top:30px">{frase}</div>'
        f'<div class="lbl" style="margin-top:44px">Lo que entiendes</div>'
        f'<div class="bubble" style="font-size:50px;margin-top:16px;padding:30px 40px">{entiendes}</div>'
        f'<div class="lbl" style="margin-top:44px">Lo que es</div><div class="p" style="margin-top:12px;font-size:44px">{es}</div>'
        + (f'<div class="lbl" style="margin-top:30px;font-size:24px">{pie}</div>' if pie else ""), folio=folio)
TRADUCTOR = [
 portada("Traductor de la Rama · ep. 3", 'Lo que dice la Rama vs. <span class="hl">lo que entiendes</span>', folio=(1, M), size=110)
   .replace('class="kicker"', 'class="kicker" style="font-size:25px"').replace('<div class="clip"></div>', ''),
 traduccion("Folio 2 · Obedézcase y cúmplase", "OBEDÉZCASE Y CÚMPLASE", "«¿Me están regañando?»",
            '<span class="hl">Volvió del superior.</span> El juez de primera instancia acata lo que decidió el tribunal y ordena cumplirlo.',
            "CGP, art. 329", (2, M)),
 traduccion("Folio 3 · Traslado secretarial", "TRASLADO SECRETARIAL", "«¿Trasladaron a la secretaria?»",
            'La otra parte tiene <span class="hl">3 días</span> para pronunciarse. Se fija en lista un día y corre desde el siguiente. Sin auto.',
            "CGP, art. 110 (salvo norma en contrario)", (3, M)),
 traduccion("Folio 4 · Proceso privado", "PROCESO PRIVADO", "«¿Me lo escondieron?»",
            'Tiene <span class="hl">reserva:</span> en la consulta pública no se ven sus datos.', "", (4, M)),
 lamina("Folio 5 · Con honestidad",
        '<div class="note" style="font-size:56px;margin-top:70px;padding:44px 46px">Los procesos con reserva legal <b>no se pueden vigilar,</b> tampoco con JustiBot.</div>'
        '<div class="p" style="margin-top:70px">Los demás, sí: cada actuación nueva te llega en el <span class="hl">reporte diario,</span> con fecha y descripción.</div>',
        folio=(5, M)),
 cierre("Folio 6 · Cierre", '¿Cuál te confundió primero? <span class="hl">Responde 1, 2 o 3.</span>', folio=(M, M), frase_size=78,
        sub="Cada actuación nueva, en tu correo con fecha y descripción."),
]

# ---------- 3. Vacaciones con el portátil (sáb 19, reel 1080x1920) ----------
CASILLA = ('<span style="display:inline-block;width:62px;height:62px;border:6px solid #0a1525;border-radius:8px;'
           'vertical-align:-8px;margin-right:30px;position:relative;background:#fff">{x}</span>')
CHECK = ('<span style="position:absolute;left:12px;top:-6px;width:24px;height:46px;border:solid #1d4ed8;'
         'border-width:0 10px 10px 0;transform:rotate(40deg)"></span>')
def item(txt, marcado=False, hl=False):
    t = f'<span class="hl">{txt}</span>' if hl else txt
    return (f'<div class="t a" style="font-weight:800;font-size:70px;padding:24px 0;border-bottom:3px dashed rgba(10,21,37,.18)">'
            f'{CASILLA.format(x=CHECK if marcado else "")}{t}</div>')
PORTATIL = [
 (4200, A(portada("Vacancia", '20 de diciembre. Todos se van. <span class="hl">Tú llevas el portátil</span>… por si acaso.',
                  size=118, sello="", tall=True))),
 (4200, A(lamina("Lista de equipaje", '<div style="margin-top:20px">'
        + item("Bloqueador") + item("Chanclas") + item("Regalos")
        + item("Portátil", True, True) + item("Cargador", True) + item("Clave de la Rama", True) + '</div>', tall=True))),
 (3200, A(lamina("Día 1 de playa", '<div class="h" style="font-size:110px;margin-top:80px">Día 1 de playa: <span class="hl">abriendo portales</span> con el wifi del hotel.</div>', tall=True))),
 (3600, A(lamina("Mientras tanto", '<div class="note" style="font-size:76px;margin-top:80px;padding:56px 54px">Mientras tanto, el reporte llegó al correo. <b>Todos los días,</b> haya o no novedades.</div>', tall=True))),
 (3600, A(lamina("La vuelta", '<div class="h" style="font-size:104px;margin-top:80px">Despachos de vuelta: <span class="hl">martes 12 de enero.</span></div>'
        '<div class="p" style="font-size:64px;margin-top:70px">El portátil puede quedarse en la maleta.</div>', tall=True))),
 (4200, A(cierre("Cierre", '¿Llevas el portátil en vacancia? <span class="hl">Sí o no.</span>', sello="", tall=True, frase_size=110))),
]

# ---------- 4. Sin novedad, doctor ep. 4 (jue 24) ----------
M = 5
SINNOVEDAD = [
 lamina("Sin novedad, doctor · ep. 4",
        '<div class="h" style="font-size:112px;margin-top:60px">24 de diciembre. <span class="hl">Parte del día:</span> sin novedad, doctor.</div>',
        folio=(1, M), sello="DESLIZA →") + '<div class="clip"></div>',
 lamina("Folio 2 · Vacancia", '<div class="big" style="font-size:170px;margin-top:40px">Vacancia</div>'
        '<div class="h" style="font-size:84px;margin-top:40px">Estamos en vacancia: <span class="hl">del 20 de diciembre al 10 de enero.</span></div>', folio=(2, M)),
 lamina("Folio 3 · El reporte", '<div class="h" style="font-size:96px;margin-top:60px">Y el reporte llegó igual.</div>'
        '<div class="p" style="font-size:60px;margin-top:50px"><span class="hl" style="font-weight:900">Todos los días,</span> haya o no novedades.</div>', folio=(3, M)),
 lamina("Folio 4 · De turno", '<div class="note" style="font-size:54px;margin-top:80px;padding:44px 46px">Algunos despachos siguen de turno. Si algo se mueve, sale en el reporte <b>con fecha y descripción.</b></div>'
        '<div class="lbl" style="margin-top:70px">Ejemplo ficticio</div>', folio=(4, M)),
 cierre("Folio 5 · Cierre", '¿Revisas procesos en Navidad? <span class="hl">Sí o no.</span>', folio=(M, M), frase_size=84,
        captura="17_actuaciones.jpg"),
]

if __name__ == "__main__":
    what = sys.argv[1:] or ["tabla", "traductor", "portatil", "sinnovedad"]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "tabla" in what: shoot(b, "cuando_vence_vacancia", TABLA)
        if "traductor" in what: shoot(b, "traductor_rama_ep3", TRADUCTOR)
        if "portatil" in what: render_reel(b, "vacaciones_portatil", PORTATIL)
        if "sinnovedad" in what: shoot(b, "sin_novedad_ep4", SINNOVEDAD)
        b.close()
    print("listo")
