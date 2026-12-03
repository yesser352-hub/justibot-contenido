"""ESTILO EXPEDIENTE — estilo vigente de JustiBot desde el 30-nov-2026 (decisión de Carol).
Carruseles, posts, portadas de reels de marca e historias: una hoja de papel crema sobre el escritorio azul marino,
título con resaltador amarillo, etiqueta mono «EXPEDIENTE · SERIE», pie «FOLIO N DE M», sellos rojos y notas adhesivas.

Uso desde un script de la semana:
    from estilo_expediente import portada, lamina, concepto, cierre, historia, shoot, render_reel, OUT
    slides = [portada("Serie", 'Título con <span class="hl">frase clave</span>', folio=(1,5)), ...]
    shoot(b, "nombre", slides)                 # PNG 1080x1350 en out/nombre/
    shoot(b, "historia", [historia(...)], 1920) # PNG 1080x1920
    render_reel(b, "nombre", [(ms, html_1920), ...])   # MP4 1080x1920 (portada = primera escena completa)
Después: slideshow.py out/nombre video.mp4 4  y  add_music.py video.mp4 ../musica/<canción>.mp3 final.mp4
Clases útiles dentro de las láminas: .hl (resaltador), .big (sigla enorme azul), .note (nota adhesiva),
.p (texto), .small (texto pequeño), .a (entra animado en reels), .s (sello que «cae» en reels).
"""
import shutil, subprocess, pathlib

ROOT = pathlib.Path(__file__).parent.resolve()
OUT = ROOT / "out"
NM = ROOT / "node_modules/@fontsource"
LOGO = (ROOT / "logo.png").as_uri()
CAPTURAS = ROOT / "capturas"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:var(--w);height:var(--h);overflow:hidden}
body{background:#0a1525;color:#0a1525;font-family:'Inter Display',Inter,sans-serif;-webkit-font-smoothing:antialiased}
.desk{position:absolute;inset:0;background:radial-gradient(ellipse 70% 50% at 20% 0%,rgba(59,130,246,.45),transparent 70%),#0a1525}
.paper{position:absolute;left:70px;right:70px;top:120px;bottom:120px;background:#f6f1e4;border-radius:10px;box-shadow:0 40px 90px rgba(0,0,0,.55);transform:rotate(-1.2deg);padding:90px 80px;overflow:hidden}
.paper:before{content:"";position:absolute;left:0;right:0;top:0;height:22px;background:#3b82f6}
.paper:after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(transparent 0 66px,rgba(10,21,37,.07) 66px 68px);pointer-events:none}
.paper>*{position:relative;z-index:1}
.clip{position:absolute;top:84px;right:150px;width:70px;height:150px;border:10px solid #94a3b8;border-radius:40px;transform:rotate(8deg);z-index:3}
.kicker{font-family:'IBM Plex Mono',monospace;font-weight:500;letter-spacing:.14em;text-transform:uppercase;font-size:28px;color:#3b4a66}
.h{font-weight:900;font-size:104px;line-height:1.02;letter-spacing:-.035em;margin-top:40px}
.hl{background:linear-gradient(transparent 52%,#fde047 52% 92%,transparent 92%);padding:0 6px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.stamp{position:absolute!important;right:60px;bottom:110px;border:8px solid #dc2626;color:#dc2626;font-weight:900;font-size:58px;padding:14px 28px;transform:rotate(-9deg);opacity:.9;z-index:4;white-space:nowrap;letter-spacing:.02em}
.p{font-weight:600;font-size:48px;line-height:1.35;margin-top:44px;color:#1e293b}
.small{font-weight:600;font-size:34px;line-height:1.35;margin-top:30px;color:#475569}
.big{font-weight:900;font-size:200px;letter-spacing:-.05em;line-height:.9;color:#1d4ed8;margin-top:50px}
.note{margin-top:40px;background:#fde047;padding:34px 38px;font-weight:700;font-size:40px;line-height:1.3;transform:rotate(1.2deg);box-shadow:0 10px 24px rgba(0,0,0,.15)}
.note b{font-weight:900}
.foot{position:absolute!important;left:80px;bottom:60px;font-size:24px;color:#64748b;font-family:'IBM Plex Mono',monospace;letter-spacing:.14em}
.cta{display:inline-block;white-space:nowrap;background:#1d4ed8;color:#fff;font-weight:900;font-size:36px;padding:30px 46px;border-radius:999px;margin-top:44px}
.logo{width:300px;height:auto;display:block;filter:invert(1) brightness(.2);margin-left:-14px}
.bubble{margin-top:50px;background:#fff;border:3px solid #cbd5e1;border-radius:36px 36px 36px 8px;padding:40px 44px;font-weight:700;font-size:58px;line-height:1.2;box-shadow:0 12px 26px rgba(10,21,37,.12)}
.who{display:flex;align-items:center;gap:20px;margin-bottom:22px;font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:26px;letter-spacing:.08em;color:#64748b}
.who i{width:56px;height:56px;border-radius:50%;background:#cbd5e1;display:block}
.row{display:flex;gap:26px;align-items:baseline;border-bottom:3px dashed rgba(10,21,37,.18);padding:26px 0}
.row .d{font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:32px;color:#1d4ed8;min-width:230px}
.row .t{font-weight:700;font-size:42px;line-height:1.25}
.lbl{font-family:'IBM Plex Mono',monospace;font-weight:500;font-size:26px;letter-spacing:.12em;text-transform:uppercase;color:#64748b;margin-top:40px}
.blue{color:#1d4ed8}
.shot{margin-top:46px;border:10px solid #fff;box-shadow:0 18px 40px rgba(10,21,37,.3);transform:rotate(2deg);overflow:hidden}
.shot img{display:block;width:100%;height:270px;object-fit:cover;object-position:left top;image-rendering:pixelated}
.paper.tall{display:flex;flex-direction:column;justify-content:center;padding-bottom:200px}
.paper.tall>.kicker{position:absolute;top:120px;left:80px;right:80px}
.paper.tall .logo{width:380px}
.tape{position:absolute;top:-18px;left:40%;width:150px;height:40px;background:rgba(253,224,71,.75);transform:rotate(-4deg)}
"""

def HEAD(w=1080, h=1350):
    return (f'<!doctype html><html><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{(NM/"ibm-plex-mono/500.css").as_uri()}">'
            f'<style>:root{{--w:{w}px;--h:{h}px}}{CSS}</style></head><body>')

def _paper(inner, tall=False, story=False, extra_desk="", style=""):
    st = ""; cls = "paper tall" if tall else "paper"
    if tall:  # 1080x1920: papel más alto; zona segura 250 px arriba y abajo
        st = "top:200px;bottom:200px;padding:120px 80px;"
    if story:  # historia: 400 px libres abajo para el sticker
        st = "top:200px;bottom:440px;padding:110px 80px;"
    return f'<div class="desk"></div>{extra_desk}<div class="{cls}" style="{st}{style}">{inner}</div>'

def _foot(folio):
    if not folio: return ""
    n, m = folio
    return f'<div class="foot">FOLIO {n} DE {m}</div>'

def portada(serie, titulo, sub="", folio=None, size=104, sello="DESLIZA →", tall=False, clip=True, anim=False):
    a = ' a' if anim else ''
    inner = (f'<div class="kicker{a}">EXPEDIENTE · {serie}</div>'
             f'<div class="h{a}" style="font-size:{size}px">{titulo}</div>'
             + (f'<div class="p{a}">{sub}</div>' if sub else "")
             + (f'<div class="stamp{" s" if anim else ""}">{sello}</div>' if sello else "") + _foot(folio))
    return _paper(inner, tall=tall) + ('<div class="clip"></div>' if clip else "")

def lamina(kicker, inner, folio=None, sello="", tall=False, sello_style=""):
    body = f'<div class="kicker">{kicker}</div>{inner}'
    if sello: body += f'<div class="stamp" style="{sello_style}">{sello}</div>'
    return _paper(body + _foot(folio), tall=tall)

def concepto(kicker, big, texto, nota="", folio=None, big_size=200, tall=False):
    inner = (f'<div class="big" style="font-size:{big_size}px">{big}</div><div class="p">{texto}</div>'
             + (f'<div class="note">{nota}</div>' if nota else ""))
    return lamina(kicker, inner, folio, tall=tall)

def cierre(kicker, frase, sub="", folio=None, sello="REVISADO ✓", captura=None, tall=False, frase_size=72, sub_size=40):
    shot = ""
    if captura:
        shot = (f'<div class="shot" style="position:relative"><div class="tape"></div>'
                f'<img src="{(CAPTURAS/captura).as_uri()}"></div>')
    inner = (f'<div class="kicker">{kicker}</div>'
             f'<img class="logo" src="{LOGO}" style="margin-top:{0 if tall else 46}px">'
             f'<div class="h" style="font-size:{frase_size}px;margin-top:40px">{frase}</div>'
             + (f'<div class="p" style="font-size:{sub_size}px;margin-top:30px">{sub}</div>' if sub else "")
             + f'<div class="cta">Pruébalo gratis · www.justibot.com.co</div>' + shot
             + (f'<div class="stamp" style="top:80px;bottom:auto;right:50px;font-size:44px">{sello}</div>' if sello else "")
             + _foot(folio))
    return _paper(inner, tall=tall)

def historia(kicker, titulo, texto="", nota="", size=96, sticker="Responde aquí ↓"):
    """1080x1920. Deja 400 px libres abajo; el texto del sticker va sobre el escritorio, encima del espacio libre."""
    inner = (f'<div class="kicker">{kicker}</div><div class="h" style="font-size:{size}px">{titulo}</div>'
             + (f'<div class="p">{texto}</div>' if texto else "") + (f'<div class="note">{nota}</div>' if nota else ""))
    lbl = (f'<div style="position:absolute;left:0;right:0;top:1500px;text-align:center;color:#f6f1e4;font-weight:900;'
           f'font-size:46px;z-index:5">{sticker}</div>') if sticker else ""
    return _paper(inner, story=True) + lbl

def shoot(b, name, slides, h=1350):
    """Fotos PNG 1080 x h de cada lámina en out/<name>/<name>_N.png."""
    d = OUT / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    pg = b.new_page(viewport={"width": 1080, "height": h})
    files = []
    for i, s in enumerate(slides, 1):
        hf = d / f"_{i}.html"; hf.write_text(HEAD(1080, h) + s + "</body></html>")
        pg.goto(hf.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        f = d / f"{name}_{i}.png"; pg.screenshot(path=str(f)); files.append(f); hf.unlink()
    pg.close(); return files

# Animación para reels: .a entra subiendo y aparece en cascada; .s es un sello que cae (escala) al final.
# Usa las propiedades translate/scale para no pisar el giro (transform) del papel, la nota o el sello.
ANIM_JS = r"""
window.setT=function(t){
  const els=[...document.querySelectorAll('.a')];
  els.forEach((el,i)=>{const st=60+i*230;const p=Math.min(1,Math.max(0,(t-st)/480));const e=1-Math.pow(1-p,3);
    el.style.opacity=e; el.style.translate=`0 ${50*(1-e)}px`;});
  const n=els.length;
  document.querySelectorAll('.s').forEach(el=>{const st=200+n*230;const p=Math.min(1,Math.max(0,(t-st)/260));
    el.style.opacity=.9*p; el.style.scale=`${1.8-0.8*p}`;});
  const pp=document.querySelector('.paper'); if(pp){pp.style.scale=`${1+0.012*Math.min(1,t/4000)}`;}
};
"""

def render_reel(b, name, scenes, fps=30):
    """scenes = [(duración_ms, html_1080x1920)]. Los primeros fotogramas son la primera escena completa (portada)."""
    tmp = OUT / f"_{name}"; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    pg = b.new_page(viewport={"width": 1080, "height": 1920})
    n = 0
    def load(html):
        hf = tmp / "scene.html"; hf.write_text(HEAD(1080, 1920) + html + f"<script>{ANIM_JS}</script></body></html>")
        pg.goto(hf.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
    load(scenes[0][1]); pg.evaluate("setT(6000)"); pg.screenshot(path=str(tmp/"cover.png"))
    for _ in range(3):
        shutil.copy(tmp/"cover.png", tmp/f"f{n:05d}.png"); n += 1
    for dur, html in scenes:
        load(html)
        for k in range(int(dur*fps/1000)):
            pg.evaluate(f"setT({k*1000/fps})"); pg.screenshot(path=str(tmp/f"f{n:05d}.png")); n += 1
    pg.close()
    out = OUT / f"{name}.mp4"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate",str(fps),"-i",str(tmp/"f%05d.png"),
                    "-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-pix_fmt","yuv420p",
                    "-crf","18","-preset","veryfast","-c:a","aac","-movflags","+faststart",str(out)], check=True)
    shutil.copy(tmp/"cover.png", OUT/f"{name}_portada.png")
    shutil.rmtree(tmp); return out
