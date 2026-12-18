"""Semana del 21 al 27 de diciembre de 2026 (viernes 18-dic, a pedido de Carol). ESTILO EXPEDIENTE.
Textos de los guiones aprobados en guiones/piezas/:
  correo     · lun 21 · El correo de los juzgados también entra en vacancia (carrusel 6)
  pasos      · mié 23 · Referidos: cómo funciona en 3 pasos (carrusel 6)
  historias  · 1-ene, 8-ene y 13-ene · cuenta regresiva de referidos (3)
  carta      · mié 23 · Carta al Niño Dios (post 1 + reel TikTok con voz)
  objecion   · vie 25 · Objeción ep. 4 (reel con voz)
  cerebro    · dom 27 · Tu cerebro en vacancia (reel con voz)
Uso: python3 semana_2026-12-21.py [nombres]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, cierre, historia, shoot, render_reel, LOGO
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|bubble|cta|logo|small|row)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')
def H(t, s=104, mt=60): return f'<div class="h" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def P(t, s=50, mt=50): return f'<div class="p" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def N(t, s=50, mt=60): return f'<div class="note" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def hl(t): return f'<span class="hl">{t}</span>'

# ---------- Correo en vacancia: carrusel ----------
M = 6
CORREO = [
 portada("Vacancia", f'Ese memorial por correo {hl("no le va a llegar")} al juzgado.', folio=(1, M), size=122),
 lamina("Folio 2 · El bloqueo", H("Correo institucional suspendido", 78, 50)
        + '<div style="margin-top:40px"><div class="row"><div class="d" style="font-size:38px;min-width:190px">Desde</div><div class="t" style="font-size:54px">19 de diciembre, 00:00</div></div>'
          f'<div class="row"><div class="d" style="font-size:38px;min-width:190px">Hasta</div><div class="t" style="font-size:54px">{hl("11 de enero, 23:59")}</div></div></div>'
        + '<div class="small" style="margin-top:50px;font-size:36px">Circular PCSJC26-51 del Consejo Superior de la Judicatura</div>', folio=(2, M)),
 lamina("Folio 3 · Qué quiere decir", H(f'No recibe. {hl("Tampoco envía.")}', 130) + N("¿Ya lo mandaste? Vuelve a enviarlo desde el <b>12 de enero.</b>", 54, 90), folio=(3, M)),
 lamina("Folio 4 · No todo para", H("Siguen, entre otros:", 76, 50)
        + H(f'{hl("juzgados penales municipales")} y {hl("ejecución de penas.")}', 84, 40) + P("También tutelas y hábeas corpus.", 56, 60), folio=(4, M)),
 lamina("Folio 5 · Ojo", '<div class="big" style="font-size:170px;margin-top:40px">Ojo</div>' + P("La circular no trae lista de excepciones.", 52, 40)
        + N("¿Es urgente? <b>Confirma el canal y el turno</b> con el consejo seccional de tu distrito.", 52, 60), folio=(5, M)),
 cierre("Folio 6 · Cierre", f'Los despachos vuelven el {hl("martes 12 de enero.")} Guárdalo.', folio=(M, M), frase_size=80,
        sub='<span style="font-weight:900;color:#1d4ed8">¿Te rebotó un correo en vacancia? Sí o no.</span>'),
]

# ---------- Referidos en 3 pasos: carrusel ----------
PASOS = [
 portada("Referidos", f'Regala JustiBot hasta el 31 de enero. {hl("Y gana el 15 %.")}', folio=(1, M), size=116),
 lamina("Folio 2 · Paso 1", '<div class="big">1</div>' + H(f'{hl("Pide tu código.")}', 104, 30) + P("Entra a www.justibot.com.co y toca «Quiero ser afiliado».", 52), folio=(2, M)),
 lamina("Folio 3 · Paso 2", '<div class="big">2</div>' + H(f'{hl("Compártelo.")}', 104, 30)
        + P("Tu colega se registra con tu código hasta el 15 de enero y prueba cualquier plan gratis hasta el 31.", 48, 40)
        + N("¿Por qué el 31? Los juzgados vuelven el 12.", 44, 46), folio=(3, M)),
 lamina("Folio 4 · Paso 3", '<div class="big">3</div>' + H(f'{hl("Gana el 15 %.")}', 104, 30) + P("Cuando tu colega pague, cada mes que siga siendo cliente.", 54), folio=(4, M)),
 lamina("Folio 5 · Letra grande", '<div style="margin-top:30px">' + "".join(
        f'<div class="row" style="padding:32px 0"><div class="t" style="font-size:48px">{t}</div></div>' for t in [
        hl("Solo aplica con código."), "Con todo incluido: también las superintendencias.",
        "Si al final no paga, vuelve a Starter y no pierde sus procesos.", "Top 3 de afiliados: premios y meses gratis."]) + '</div>', folio=(5, M)),
 cierre("Folio 6 · Cierre", f'¿A qué colega se lo regalas? {hl("Etiquétalo.")}', folio=(M, M), frase_size=92),
]

PIE = ('<div class="small" style="font-size:32px;margin-top:40px">Cualquier plan, con todo incluido. Solo con código.</div>')
def hist(k, t, x):
    h = historia("Referidos · " + k, t, x + PIE, size=92, sticker="")
    return h.replace('<div class="kicker">', f'<img class="logo" src="{LOGO}" style="width:260px;margin-bottom:40px"><div class="kicker">', 1)
HISTORIAS = [
 hist("Faltan 2 semanas", f'Tu colega tiene {hl("hasta el 15 de enero")} para registrarse con tu código.', "Prueba cualquier plan gratis hasta el 31."),
 hist("Falta 1 semana", f'¿Ya compartiste tu código? El registro va {hl("hasta el 15 de enero.")}', "Cuando tu colega pague, ganas el 15 %."),
 hist("Faltan 2 días", f'El viernes 15 es el {hl("último día para registrarse")} con código.', "La prueba gratis dura hasta el 31."),
]

# ---------- Carta al Niño Dios ----------
def linea(n, t, s=46):
    return f'<div class="row" style="padding:9px 0"><div class="d" style="min-width:44px;font-size:{s-4}px">{n}.</div><div class="t" style="font-size:{s}px">{t}</div></div>'
PEDIDOS = ["Que el captcha me reconozca a la primera.", "Que nadie más me mande un «PROCESOS FINAL v3».",
           "Que lo que está al despacho… salga del despacho.", "Que ningún cliente escriba «¿y lo mío?» el 24."]
CARTA_POST = [lamina("Carta · Navidad del litigante", H(hl("Querido Niño Dios:"), 80, 14)
   + P("Este año me porté bien y radiqué a tiempo. Te pido poquito:", 38, 18) + '<div style="margin-top:4px">'
   + "".join(linea(i+1, t, 37) for i, t in enumerate(PEDIDOS)) + '</div>'
   + '<div style="font-weight:700;font-size:36px;line-height:1.25;margin-top:22px">Con cariño,<br><b style="font-weight:900">Un litigante en vacancia</b></div>'
   + '<div style="font-style:italic;font-weight:600;font-size:32px;margin-top:12px;color:#475569">P. D.: el reporte diario ya lo tengo.</div>'
   + f'<div style="position:absolute;left:80px;right:80px;bottom:24px;display:flex;align-items:center;gap:26px"><img src="{LOGO}" style="width:150px;filter:invert(1) brightness(.2)">'
     '<span style="font-weight:800;font-size:28px;color:#1d4ed8">Pruébalo gratis · www.justibot.com.co</span></div>',
   sello="RADICADA ✓", sello_style="bottom:235px;right:40px;font-size:42px")]
CARTA = [
 (3600, A(lamina("Carta · Navidad del litigante", H(hl("Querido Niño Dios:"), 120) + P("Este año me porté bien y radiqué a tiempo.", 66), tall=True) + '<div class="clip"></div>')),
 (3800, A(lamina("Te pido poquito", '<div class="big">1</div>' + H(f'Que el captcha me reconozca {hl("a la primera.")}', 106), tall=True))),
 (3400, A(lamina("Te pido poquito", '<div class="big">2</div>' + H(f'Que nadie más me mande un {hl("«PROCESOS FINAL v3».")}', 100), tall=True))),
 (3400, A(lamina("Te pido poquito", '<div class="big">3</div>' + H(f'Que lo que está al despacho… {hl("salga del despacho.")}', 104), tall=True))),
 (3400, A(lamina("Te pido poquito", '<div class="big">4</div>' + H("Que ningún cliente escriba", 100) + '<div class="bubble" style="font-size:80px">«¿Y lo mío?»</div>' + P("el 24.", 66), tall=True))),
 (4600, A(cierre("Radicada", f'P. D.: el reporte diario ya lo tengo. {hl("¿Tú qué le pides?")}', sub="Una palabra.", sello="", tall=True, frase_size=92, sub_size=58))),
]

# ---------- Objeción ep. 4 ----------
OBJECION = [
 (3600, A(lamina("Expediente · Objeción · ep. 4", '<div class="bubble" style="font-size:104px;font-weight:900;padding:60px 56px"><div class="who" style="font-size:34px"><i></i>comentario</div>«En vacancia no lo necesito.»</div>', tall=True) + '<div class="clip"></div>')),
 (4400, A(lamina("Vacancia", H("20 de diciembre", 112) + H(f'al {hl("10 de enero")}', 112, 20) + P("Muchos despachos paran.", 64), tall=True))),
 (3800, A(lamina("Pero no todos", '<div class="lbl" style="font-size:38px">Siguen</div>' + H(f'{hl("penales municipales")}', 108, 30) + H(f'{hl("ejecución de penas")}', 108, 40), tall=True))),
 (3200, A(lamina("Y también", H(f'Tutela y hábeas corpus: {hl("también.")}', 124), tall=True))),
 (4000, A(lamina("El reporte", H(f'Llega {hl("todos los días,")}', 130) + P("haya o no novedades.", 76), tall=True))),
 (3800, A(lamina("El parte del día", N("«Sin novedad, doctor»", 104, 0) + P("Cierras el correo y sigues.", 64, 90), tall=True))),
 (3600, A(cierre("Cierre", f'¿Trabajas en vacancia? {hl("Sí o no.")}', sello="", tall=True, frase_size=112))),
]

# ---------- Tu cerebro en vacancia ----------
def dia(n, t, extra="", s=112): return A(lamina("Tu cerebro en vacancia", f'<div class="big" style="font-size:230px;margin-top:0;white-space:nowrap">Día {n}</div>' + H(t, s, 50) + extra, tall=True))
CEREBRO = [
 (3600, A(lamina("Expediente · Vacancia", H(f'Tu cerebro {hl("en vacancia")}', 130, 0) + '<div class="lbl" style="font-size:44px">Día 1</div><div class="bubble" style="font-size:72px">Hoy no abro ni un portal.</div>', tall=True) + '<div class="clip"></div>')),
 (2600, dia(2, hl("¿Y si salió algo?"))),
 (3800, dia(3, f'Es vacancia. {hl("Respira.")}')),
 (3000, dia(5, f'«Solo un {hl("momentico»")}')),
 (3600, A(lamina("Día 5, dos horas después", '<div class="big" style="font-size:330px;letter-spacing:-.02em;margin-top:0">14</div>' + H(f'pestañas {hl("y el almuerzo frío")}', 112, 40), tall=True))),
 (4600, A(lamina("Día 8 · Reporte del día", '<div class="row"><div class="d" style="font-size:40px;min-width:300px">Proceso A</div><div class="t" style="font-size:58px">Sin novedad</div></div>'
        '<div class="row"><div class="d" style="font-size:40px;min-width:300px">Proceso B</div><div class="t" style="font-size:58px">Sin novedad</div></div>'
        '<div class="row"><div class="d" style="font-size:40px;min-width:300px">Proceso C</div><div class="t" style="font-size:58px">Sin novedad</div></div>'
        + N("Cierras el correo.", 76, 80) + '<div class="lbl">Ejemplo ficticio</div>', tall=True))),
 (4000, A(cierre("Cierre", f'¿En qué día abriste el portátil? {hl("Un número.")}', sello="", tall=True, frase_size=104))),
]

# ---------- Referidos en 3 pasos: reel con voz (cambio pedido por Carol, 18-dic) ----------
PASOS_REEL = [
 (4200, A(portada("Referidos", f'Regala JustiBot. {hl("Y gana el 15&nbsp;%.")}', sub="En 3 pasos.", sello="", size=138, tall=True))),
 (4200, A(lamina("Paso 1", '<div class="big" style="font-size:330px;margin-top:0">1</div>' + H(hl("Pide tu código."), 120, 40)
    + '<div class="cta" style="font-size:54px;padding:38px 58px;margin-top:60px;align-self:flex-start">Quiero ser afiliado</div>', tall=True))),
 (4600, A(lamina("Paso 2", '<div class="big" style="font-size:330px;margin-top:0">2</div>' + H(hl("Compártelo."), 120, 40)
    + P("Tu colega se registra hasta el 15 de enero y prueba cualquier plan gratis.", 60), tall=True))),
 (4200, A(lamina("Su prueba", H("Gratis hasta el", 92, 0) + '<div class="big" style="font-size:230px;margin-top:30px">31 de<br>enero</div>'
    + N("Los juzgados vuelven el 12.", 56, 70), tall=True))),
 (4600, A(lamina("Paso 3", '<div class="big" style="font-size:330px;margin-top:0">3</div>' + H(hl("Gana el 15 %."), 120, 40)
    + P("Cada mes, mientras tu colega siga siendo cliente.", 60), tall=True))),
 (4600, A(lamina("Letra grande", H(f'Con todo {hl("incluido.")}', 120, 0) + P("También las superintendencias.", 60)
    + N("¿Al final no paga? <b>No pierde sus procesos.</b>", 56, 70), tall=True))),
 (4000, A(cierre("Cierre", f'¿A qué colega se lo regalas? {hl("Etiquétalo.")}', sello="", tall=True, frase_size=104))),
]

REELS = {"pasosreel": ("referidos_3_pasos", PASOS_REEL), "carta": ("carta_nino_dios", CARTA),
         "objecion": ("objecion_ep4", OBJECION), "cerebro": ("cerebro_vacancia", CEREBRO)}
if __name__ == "__main__":
    what = sys.argv[1:] or ["correo", "pasos", "historias", "cartapost", *REELS]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "prueba" in what:  # un cuadro final por escena, para revisar antes de renderizar
            from estilo_expediente import HEAD, OUT, ANIM_JS
            for k, (n, sc) in REELS.items():
                pg = b.new_page(viewport={"width": 1080, "height": 1920})
                for i, (_, h) in enumerate(sc, 1):
                    f = OUT / f"_p_{k}.html"; f.parent.mkdir(exist_ok=True); f.write_text(HEAD(1080, 1920) + h + f"<script>{ANIM_JS}</script></body></html>")
                    pg.goto(f.as_uri()); pg.wait_for_timeout(250); pg.evaluate("setT(9000)"); pg.screenshot(path=str(OUT / f"p_{k}_{i}.png"))
                pg.close()
        if "correo" in what: shoot(b, "correo_vacancia", CORREO)
        if "pasos" in what: shoot(b, "referidos_3_pasos", PASOS)
        if "historias" in what: shoot(b, "historia_referidos", HISTORIAS, 1920)
        if "cartapost" in what: shoot(b, "carta_post", CARTA_POST)
        for k in REELS:
            if k in what: render_reel(b, *REELS[k])
        b.close()
    print("listo", what)
