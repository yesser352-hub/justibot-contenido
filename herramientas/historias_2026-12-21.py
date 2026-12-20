"""Historias de la semana del 21 al 27-dic-2026 (domingo 20-dic, community manager). ESTILO EXPEDIENTE.
Uso: python3 historias_2026-12-21.py  -> out/historia_semana/"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from estilo_expediente import historia, shoot, LOGO
from playwright.sync_api import sync_playwright
hl = lambda t: f'<span class="hl">{t}</span>'
def con_logo(h): return h.replace('<div class="kicker">', f'<img class="logo" src="{LOGO}" style="width:260px;margin-bottom:40px"><div class="kicker">', 1)
H = [
 historia("Vacancia · Encuesta", f'Primer lunes de vacancia. {hl("¿Ya abriste el portátil?")}', "Aquí nadie juzga.", size=112),
 historia("Caso real · Video nuevo", f'Le faltaron {hl("menos de 3 meses")} de experiencia.', "El Consejo de Estado anuló su elección como rector.", size=112, sticker="Mira el video completo ↓"),
 historia("Vacancia · Guárdalo", f'Los despachos vuelven el {hl("martes 12 de enero.")}', "El lunes 11 es festivo.", size=112, sticker="Pon el recordatorio ↓"),
]
with sync_playwright() as p:
    b = p.chromium.launch(); print(shoot(b, "historia_semana", [con_logo(h) for h in H], 1920)); b.close()
