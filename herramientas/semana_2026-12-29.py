"""29-dic · Pedido de Carol: carrusel con TODOS los regalos de los premios de referidos (antes era un post de una imagen).
Pieza: 2026-12-28-referidos-premio-primer-puesto · sale mar 5-ene 12:15 p. m. (IG y FB). El TikTok sigue siendo el video con voz.
Uso: python3 semana_2026-12-29.py"""
import sys

import importlib.util as _u
_sp = _u.spec_from_file_location("s26", __file__.replace("semana_2026-12-29.py", "semana_2026-12-26.py")); s26 = _u.module_from_spec(_sp); _sp.loader.exec_module(s26)
from estilo_expediente import lamina, cierre, shoot, LOGO
from playwright.sync_api import sync_playwright
from ilu_premios import REGALOS
H, P, S, N, hl, fila = s26.H, s26.P, s26.S, s26.N, s26.hl, s26.fila

def MUG(w=300):
    return (f'<svg width="{w}" viewBox="0 0 300 220" xmlns="http://www.w3.org/2000/svg">'
      '<defs><linearGradient id="mg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dbe4f3"/><stop offset=".35" stop-color="#ffffff"/><stop offset="1" stop-color="#b8c4d8"/></linearGradient>'
      '<linearGradient id="pn2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f172a"/><stop offset=".5" stop-color="#64748b"/><stop offset="1" stop-color="#0f172a"/></linearGradient></defs>'
      '<ellipse cx="140" cy="204" rx="120" ry="12" fill="#0a1525" opacity=".18"/>'
      '<path d="M150 70 C215 70 215 165 150 160" stroke="#c7d2e3" stroke-width="22" fill="none"/>'
      '<rect x="40" y="40" width="120" height="160" rx="16" fill="url(#mg)" stroke="#94a3b8" stroke-width="2"/>'
      '<ellipse cx="100" cy="42" rx="60" ry="10" fill="#7c5a3a"/>'
      '<rect x="40" y="150" width="120" height="16" fill="#1d4ed8"/>'
      f'<image href="{LOGO}" x="62" y="80" width="76" height="56" preserveAspectRatio="xMidYMid meet" style="filter:invert(1) brightness(.2)"/>'
      '<g transform="rotate(-30 240 150)"><rect x="180" y="140" width="110" height="14" rx="7" fill="url(#pn2)"/><polygon points="290,141 306,147 290,153" fill="#94a3b8"/></g>'
      '</svg>')

def lst(items, s=40):
    return '<div style="margin-top:34px">' + "".join(
        f'<div style="display:flex;gap:22px;align-items:baseline;padding:14px 0;border-bottom:3px dashed rgba(10,21,37,.15)">'
        f'<span style="font-weight:900;color:#1d4ed8;font-size:{s}px">+</span><span style="font-weight:700;font-size:{s}px;line-height:1.25">{t}</span></div>' for t in items) + '</div>'

M = 5
SLIDES = [
  lamina("Expediente · Premios de referidos",
    H(f'Te regalamos {hl("6&nbsp;meses de JustiBot.")}', 92, 24) + H("Pero solo a uno.", 72, 18)
    + s26.HERO2(660, 390, 40), folio=(1, M), sello="DESLIZA →", sello_style="bottom:50px;right:40px;font-size:44px") + '<div class="clip"></div>',
  lamina("Folio 2 · Primer puesto",
    f'<div style="display:flex;align-items:center;gap:30px;margin-top:30px"><div class="big" style="font-size:190px;margin-top:0">1.º</div>'
    f'<div style="font-weight:900;font-size:62px;line-height:1.08">{hl("6 meses gratis")}<br>del plan que escojas</div></div>'
    + lst(["Termo con logo", "Bolígrafo grabado", "Libreta judicial 2027, con festivos y vacancia",
           "1 mes del plan Municipal para tu socio o judicante"], 36)
    + '<div style="margin-top:20px;display:flex;justify-content:center">' + REGALOS(400) + '</div>', folio=(2, M)),
  lamina("Folio 3 · Segundo y tercer puesto",
    fila("2.º", "3 meses gratis", "del plan que escojas<br>+ mug y bolígrafo")
    + fila("3.º", "1 mes gratis", "del plan que escojas<br>+ mug y bolígrafo")
    + '<div style="margin-top:30px;display:flex;justify-content:center">' + MUG(380) + '</div>', folio=(3, M)),
  lamina("Folio 4 · Cómo se gana",
    H(f'Gana quien tenga {hl("más referidos que hayan pagado.")}', 68, 20)
    + lst(["Tu colega se registra con tu código hasta el <b>15 de enero</b>",
           "El ranking cierra el <b>11 de febrero</b>",
           "Mínimo 1 referido que haya pagado"], 36)
    + N("¿No tienes código? Entra a la página y toca <b>«Quiero ser afiliado»</b>.", 36, 30)
    + S("Premios sujetos a verificación. Reglas y fechas en tu panel de afiliado.", 26, 20), folio=(4, M)),
  cierre("Folio 5", f'¿Vas por el {hl("primer puesto?")}', "Comparte tu código con tus colegas.",
         folio=(5, M), sello="HASTA EL 15 ENE", frase_size=96, sub_size=44),
]

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        print(shoot(b, "premios_carrusel", SLIDES))
        b.close()
