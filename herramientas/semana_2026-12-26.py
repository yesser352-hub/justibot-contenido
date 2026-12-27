"""Diseño del sábado 26-dic-2026 (diseñador). ESTILO EXPEDIENTE. Texto del guion aprobado y actualizado por Carol el 26-dic:
  premios · mié 30-dic 12:15 p. m. · Referidos de Navidad: estos son los premios (post 1 + video TikTok con voz y música)
Guion: guiones/piezas/2026-12-28-referidos-premio-primer-puesto.md · premios: guiones/piezas/2026-12-26-referidos-premios-definidos.md
Uso: python3 semana_2026-12-26.py [premios] [premiostt] [prueba]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, cierre, shoot, render_reel, LOGO, HEAD, OUT, ANIM_JS
from playwright.sync_api import sync_playwright

def A(html):
    html = re.sub(r'class="(kicker|h|p|note|lbl|big|cta|logo|small|row|ilu)"', r'class="\1 a"', html)
    return html.replace('class="stamp"', 'class="stamp s"')
def H(t, s=104, mt=60): return f'<div class="h" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def P(t, s=50, mt=50): return f'<div class="p" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def N(t, s=50, mt=60, extra=""): return f'<div class="note" style="font-size:{s}px;margin-top:{mt}px;{extra}">{t}</div>'
def S(t, s=34, mt=30): return f'<div class="small" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def BIG(t, s=200, mt=50): return f'<div class="big" style="font-size:{s}px;margin-top:{mt}px">{t}</div>'
def hl(t): return f'<span class="hl">{t}</span>'

# Ilustración propia (sin marcas ajenas): termo, bolígrafo y libreta 2027.
def ILU(w=300):
    return (f'<svg class="ilu" width="{w}" viewBox="0 0 300 220" xmlns="http://www.w3.org/2000/svg">'
      # libreta
      '<g transform="rotate(-6 120 130)"><rect x="40" y="60" width="150" height="150" rx="10" fill="#1d4ed8"/>'
      '<rect x="40" y="60" width="18" height="150" fill="#0a1525" opacity=".35"/>'
      + "".join(f'<circle cx="49" cy="{75+i*20}" r="4" fill="#f6f1e4"/>' for i in range(7)) +
      '<text x="122" y="128" text-anchor="middle" font-family="Inter Display,Inter,sans-serif" font-weight="900" font-size="38" fill="#f6f1e4">2027</text>'
      '<rect x="80" y="145" width="84" height="6" rx="3" fill="#fde047"/></g>'
      # bolígrafo
      '<g transform="rotate(32 210 150)"><rect x="200" y="70" width="16" height="140" rx="8" fill="#0a1525"/>'
      '<rect x="200" y="70" width="16" height="30" rx="8" fill="#64748b"/><polygon points="200,206 216,206 208,224" fill="#94a3b8"/></g>'
      # termo
      '<rect x="232" y="22" width="56" height="190" rx="22" fill="#0a1525"/><rect x="236" y="8" width="48" height="26" rx="8" fill="#64748b"/>'
      '<rect x="232" y="96" width="56" height="34" fill="#3b82f6"/></svg>')

PREMIOS = [
 ("1.º", "6 meses del plan que escojas", "+ termo con logo, bolígrafo grabado y libreta judicial 2027 + 1 mes del plan Municipal para tu socio o judicante"),
 ("2.º", "3 meses del plan que escojas", "+ mug y bolígrafo"),
 ("3.º", "1 mes del plan que escojas", "+ mug y bolígrafo"),
]
def podio(d=58, t=34, s=27, pad=13, mw=560):
    return '<div style="margin-top:20px">' + "".join(
        f'<div class="row" style="padding:{pad}px 0;align-items:flex-start"><div style="font-weight:900;font-size:{d}px;color:#1d4ed8;min-width:110px;line-height:1">{a}</div>'
        f'<div style="max-width:{mw}px"><div style="font-weight:900;font-size:{t}px;line-height:1.15">{b}</div>'
        f'<div style="font-weight:600;font-size:{s}px;line-height:1.3;color:#334155;margin-top:4px">{c}</div></div></div>' for a, b, c in PREMIOS) + '</div>'

PIE_TXT = "El ranking cierra el 11 de febrero. Mínimo 1 referido que haya pagado. Sujeto a verificación. Reglas y fechas en tu panel de afiliado."

# 26-dic (noche): gancho nuevo elegido por Carol. Sello rojo enorme «6 MESES GRATIS» y el premio en primer plano.
def HERO(ilu=260, stamp=56, h=200, registro=True, rs=24):
    reg = (f'<div class="stamp" style="position:relative!important;right:auto;bottom:auto;display:inline-block;font-size:{rs}px;border-width:5px;padding:8px 14px;margin-top:26px;transform:rotate(-4deg)">REGISTRO: HASTA EL 15 ENE</div>') if registro else ""
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;height:{h}px;margin-top:10px">'
            f'<div style="flex:none">{ILU(ilu)}</div>'
            f'<div style="text-align:right;padding-right:6px"><div class="stamp" style="position:relative!important;right:auto;bottom:auto;display:inline-block;font-size:{stamp}px;border-width:9px;padding:12px 26px;transform:rotate(-8deg);white-space:nowrap">6 MESES GRATIS</div><br>{reg}</div></div>')

POST = [lamina("Expediente · Premios",
   H(f'Te regalamos {hl("6&nbsp;meses de&nbsp;JustiBot.")} Pero&nbsp;solo&nbsp;a&nbsp;uno.', 72, 14)
   + HERO(230, 54, 180)
   + podio(d=44, t=30, s=22, pad=6, mw=680)
   + '<div style="display:flex;align-items:center;gap:28px;margin-top:14px">'
   + N("La carrera sigue abierta.", 28, 0, "padding:14px 20px;white-space:nowrap;flex:none")
   + S(PIE_TXT, 20, 0) + '</div>'
   + f'<div style="position:absolute;left:80px;right:80px;bottom:34px;display:flex;align-items:center;gap:26px"><img src="{LOGO}" style="width:170px;filter:invert(1) brightness(.2)">'
     '<span class="cta" style="font-size:30px;padding:22px 34px;margin-top:0">Pruébalo gratis · www.justibot.com.co</span></div>',
  ) + '<div class="clip"></div>']

def fila(n, a, b):
    return (f'<div class="row" style="padding:30px 0;align-items:flex-start"><div style="font-weight:900;font-size:130px;color:#1d4ed8;min-width:200px;line-height:.9">{n}</div>'
            f'<div><div style="font-weight:900;font-size:66px;line-height:1.1">{hl(a)}</div><div style="font-weight:600;font-size:50px;color:#334155;margin-top:14px">{b}</div></div></div>')

# Video de TikTok CON VOZ (pedido de Carol, 26-dic). Una escena por frase de la narración del guion.
# La voz se pone en el PC de Carol: herramientas/voz_reels/semana_2026-12-26.json (escenas con los mismos ms; la primera +100 ms por la portada). 26-dic noche: portada y frase 1 con el gancho nuevo de Carol.
POST_TT = [
 (4300, A(lamina("Expediente · Premios", H(f'Te regalamos {hl("6&nbsp;meses de JustiBot.")}', 118, 0) + H("Pero solo a uno.", 96, 30)
        + f'<div style="margin-top:70px;display:flex;flex-direction:column;align-items:center">{ILU(380)}'
        + '<div class="stamp" style="position:relative!important;right:auto;bottom:auto;display:inline-block;font-size:84px;border-width:10px;padding:14px 32px;transform:rotate(-8deg);white-space:nowrap;margin-top:-30px;background:rgba(246,241,228,.85)">6 MESES GRATIS</div></div>', tall=True)) + '<div class="clip"></div>'),
 (7000, A(lamina("Premios · 1.º puesto", BIG("1.º", 260, 0) + H(hl("6 meses del plan que escojas"), 92, 30)
        + P("+ termo con logo, bolígrafo grabado y libreta judicial 2027", 48, 34)
        + N("+ 1 mes del plan Municipal para tu socio o judicante", 46, 40)
        + '<div style="margin-top:40px">' + ILU(340) + '</div>', tall=True))),
 (5600, A(lamina("Premios · 2.º y 3.º puesto", '<div class="a">' + fila("2.º", "3 meses del plan que escojas", "+ mug y bolígrafo") + '</div>'
        + '<div class="a">' + fila("3.º", "1 mes del plan que escojas", "+ mug y bolígrafo") + '</div>', tall=True))),
 (4800, A(lamina("Las reglas", H(f'Registro con tu código: {hl("hasta el 15 de enero.")}', 100, 0)
        + N("Mínimo 1 referido que haya pagado · Sujeto a verificación · Ranking hasta el 11 de febrero", 46, 60), tall=True))),
 (4600, A(cierre("Cierre", '¿Vas por el primer puesto?', sub=f'Toca {hl("«Quiero ser afiliado».")}', sello="", tall=True, frase_size=108, sub_size=60)[:-6]
        + '<div class="stamp s" style="position:relative!important;display:inline-block;align-self:flex-start;right:auto;bottom:auto;margin:80px 0 0 20px;font-size:44px;border-width:7px">REGISTRO: HASTA EL 15 ENE</div></div>')),
]

if __name__ == "__main__":
    what = sys.argv[1:] or ["premios", "premiostt"]
    with sync_playwright() as p:
        b = p.chromium.launch()
        if "prueba" in what:
            pg = b.new_page(viewport={"width": 1080, "height": 1920})
            for i, (_, h) in enumerate(POST_TT, 1):
                f = OUT / "_p_premiostt.html"; f.parent.mkdir(exist_ok=True); f.write_text(HEAD(1080, 1920) + h + f"<script>{ANIM_JS}</script></body></html>")
                pg.goto(f.as_uri()); pg.wait_for_timeout(300); pg.evaluate("setT(9000)"); pg.screenshot(path=str(OUT / f"p_premiostt_{i}.png"))
            pg.close()
        if "premios" in what: shoot(b, "premios_referidos", POST)
        if "premiostt" in what: render_reel(b, "premios_referidos_tiktok", POST_TT)
        b.close()
    print("listo", what)
