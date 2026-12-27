"""Diseño del sábado 26-dic-2026 (diseñador). ESTILO EXPEDIENTE. Texto del guion aprobado y actualizado por Carol el 26-dic:
  premios · mié 30-dic 12:15 p. m. · Referidos de Navidad: estos son los premios (post 1 + video TikTok con voz y música)
Guion: guiones/piezas/2026-12-28-referidos-premio-primer-puesto.md · premios: guiones/piezas/2026-12-26-referidos-premios-definidos.md
Uso: python3 semana_2026-12-26.py [premios] [premiostt] [prueba]
"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import portada, lamina, cierre, shoot, render_reel, LOGO, HEAD, OUT, ANIM_JS
from playwright.sync_api import sync_playwright
from ilu_premios import REGALOS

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

# 26-dic (2.ª vuelta): Carol dice que los regalos se ven pobres. Ilustración propia más rica (vector, sin IA ni marcas ajenas):
# libreta de tapa dura con moño, termo de acero con el logo y bolígrafo metálico grabado.
def ILU2(w=620):
    logo = LOGO
    return (f'<svg class="ilu" width="{w}" viewBox="0 0 620 360" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
      '<defs>'
      '<linearGradient id="cov" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset=".55" stop-color="#1d4ed8"/><stop offset="1" stop-color="#1e3a8a"/></linearGradient>'
      '<linearGradient id="steel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1f2937"/><stop offset=".18" stop-color="#4b5563"/><stop offset=".32" stop-color="#e5e7eb"/><stop offset=".42" stop-color="#9ca3af"/><stop offset=".75" stop-color="#374151"/><stop offset="1" stop-color="#111827"/></linearGradient>'
      '<linearGradient id="cap" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0f172a"/><stop offset=".35" stop-color="#475569"/><stop offset=".5" stop-color="#cbd5e1"/><stop offset="1" stop-color="#0f172a"/></linearGradient>'
      '<linearGradient id="pen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset=".35" stop-color="#64748b"/><stop offset=".5" stop-color="#e2e8f0"/><stop offset=".7" stop-color="#334155"/><stop offset="1" stop-color="#0f172a"/></linearGradient>'
      '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset=".5" stop-color="#d97706"/><stop offset="1" stop-color="#fcd34d"/></linearGradient>'
      '<linearGradient id="rib" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ef4444"/><stop offset="1" stop-color="#b91c1c"/></linearGradient>'
      '<radialGradient id="sh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#0a1525" stop-opacity=".35"/><stop offset="1" stop-color="#0a1525" stop-opacity="0"/></radialGradient>'
      '</defs>'
      '<ellipse cx="300" cy="338" rx="290" ry="22" fill="url(#sh)"/>'
      # libreta de tapa dura
      '<g transform="rotate(-7 190 220)">'
      '<rect x="62" y="96" width="250" height="232" rx="10" fill="#e7dcc3"/>'
      '<rect x="66" y="100" width="242" height="226" rx="9" fill="#f8f4ea"/>'
      + "".join(f'<line x1="70" y1="{104+i*4}" x2="306" y2="{104+i*4}" stroke="#d6cbb2" stroke-width="1"/>' for i in range(0)) +
      '<rect x="50" y="84" width="252" height="236" rx="12" fill="url(#cov)"/>'
      '<rect x="50" y="84" width="26" height="236" rx="10" fill="#0a1525" opacity=".35"/>'
      '<rect x="88" y="104" width="196" height="196" rx="8" fill="none" stroke="url(#gold)" stroke-width="3"/>'
      '<text x="192" y="158" text-anchor="middle" font-family="IBM Plex Mono,monospace" font-weight="500" font-size="13" letter-spacing="2" fill="#fde68a">LIBRETA JUDICIAL</text>'
      '<text x="192" y="222" text-anchor="middle" font-family="Inter Display,Inter,sans-serif" font-weight="900" font-size="64" fill="url(#gold)">2027</text>'
      '<text x="192" y="254" text-anchor="middle" font-family="Inter,sans-serif" font-weight="600" font-size="14" fill="#bfdbfe">Festivos y vacancia</text>'
      '<rect x="270" y="84" width="12" height="236" fill="#0a1525" opacity=".55"/>'
      # moño rojo
      '<rect x="50" y="272" width="252" height="20" fill="url(#rib)"/><rect x="80" y="84" width="18" height="236" fill="url(#rib)"/>'
      '<g transform="translate(-71 96)"><path d="M160 186 C120 140 92 150 104 176 C112 194 140 192 160 186Z" fill="#dc2626"/><path d="M160 186 C200 140 228 150 216 176 C208 194 180 192 160 186Z" fill="#dc2626"/>'
      '<path d="M160 186 C150 214 138 232 126 246" stroke="#b91c1c" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M160 186 C170 214 184 232 196 246" stroke="#b91c1c" stroke-width="12" fill="none" stroke-linecap="round"/>'
      '<circle cx="160" cy="186" r="15" fill="#ef4444"/><path d="M110 168 C122 160 138 166 150 178" stroke="#fca5a5" stroke-width="3" fill="none" opacity=".7"/></g>'
      '</g>'
      # bolígrafo metálico grabado
      '<g transform="rotate(-24 360 300)">'
      '<rect x="250" y="288" width="250" height="20" rx="10" fill="url(#pen)"/>'
      '<rect x="300" y="286" width="56" height="24" rx="4" fill="url(#gold)"/>'
      '<polygon points="500,290 530,298 500,306" fill="#94a3b8"/><rect x="250" y="288" width="40" height="20" rx="10" fill="#0f172a"/>'
      '<rect x="262" y="281" width="70" height="7" rx="3" fill="url(#gold)"/>'
      '<text x="430" y="302" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="11" letter-spacing="1" fill="#e2e8f0" opacity=".9">JustiBot</text>'
      '</g>'
      # termo de acero con logo
      '<rect x="420" y="70" width="124" height="262" rx="40" fill="url(#steel)"/>'
      '<rect x="426" y="20" width="112" height="66" rx="18" fill="url(#cap)"/>'
      '<rect x="420" y="80" width="124" height="10" fill="#0f172a" opacity=".6"/>'
      '<rect x="420" y="250" width="124" height="14" fill="#1d4ed8"/>'
      '<rect x="448" y="96" width="10" height="220" rx="5" fill="#fff" opacity=".35"/>'
      '<circle cx="482" cy="170" r="40" fill="#0a1525" opacity=".85"/>'
      f'<image href="{logo}" xlink:href="{logo}" x="452" y="142" width="60" height="56" preserveAspectRatio="xMidYMid meet"/>'
      '</svg>')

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

def HERO2(w=820, h=470, st=64):
    return (f'<div style="position:relative;height:{h}px;margin-top:30px">'
            f'<div style="position:absolute;left:-10px;top:-10px">{REGALOS(w)}</div>'
            f'<div class="stamp" style="position:absolute!important;left:30px;right:auto;top:0px;bottom:auto;font-size:{st}px;border-width:7px;padding:10px 20px;transform:rotate(-8deg);white-space:nowrap;line-height:1;text-align:center;background:rgba(246,241,228,.92)">6 MESES GRATIS</div></div>')

# Pedido de Carol (26-dic, 3.ª vuelta): «mucha letra y no se entiende». Solo gancho + regalos + para quién + botón.
# El podio completo y las reglas van en el texto de la publicación (caption) y en el video de TikTok.
POST = [lamina("Expediente · Premios",
   H(f'Te regalamos {hl("6&nbsp;meses de JustiBot.")}', 80, 14)
   + H("Pero solo a uno.", 66, 14)
   + HERO2(700, 410, 40)
   + P(f'Para el afiliado con <b>más referidos</b>. Registro con tu código hasta el 15 de enero.', 36, 10)
   + S("Mínimo 1 referido que haya pagado · Sujeto a verificación", 22, 16)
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
        + f'<div style="margin-top:60px;display:flex;flex-direction:column;align-items:center">{REGALOS(760)}'
        + '<div class="stamp" style="position:relative!important;right:auto;bottom:auto;display:inline-block;font-size:84px;border-width:10px;padding:14px 32px;transform:rotate(-8deg);white-space:nowrap;margin-top:-30px;background:rgba(246,241,228,.85)">6 MESES GRATIS</div></div>', tall=True)) + '<div class="clip"></div>'),
 (7000, A(lamina("Premios · 1.º puesto", BIG("1.º", 260, 0) + H(hl("6 meses del plan que escojas"), 92, 30)
        + P("+ termo con logo, bolígrafo grabado y libreta judicial 2027", 48, 34)
        + N("+ 1 mes del plan Municipal para tu socio o judicante", 46, 40)
        + '<div style="margin-top:30px">' + REGALOS(600) + '</div>', tall=True))),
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
