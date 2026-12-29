"""Le pone la voz de Gonzalo (es-CO-GonzaloNeural) a los reels de marca ya renderizados.
Se corre EN EL PC DE CAROL (regla 5: la voz no sale desde la nube; el servicio de voz está bloqueado allí).

Uso:  python herramientas/voz_reels/poner_voz.py herramientas/voz_reels/semana_2026-12-07.json [--prueba]
  --prueba  usa tonos en vez de voz (para probar el montaje sin internet).

El .json trae, por reel: el video sin voz (de este repo), las escenas con su duración en ms y la frase de cada una,
la canción y el archivo de salida. Por cada escena genera la voz, la pone al inicio de la escena y, si la frase dura
más que la escena, congela el último fotograma lo necesario (nada se corta). La música queda de fondo, debajo de la voz.
"""
import json, subprocess, sys, os, pathlib, shutil, math, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
VOZ = "es-CO-GonzaloNeural"
# Voz propia en VoiceStudio (programa abierto en el mismo PC). En el .json del reel: "voz": "yesser" (parte del nombre de la voz guardada).
# Si VoiceStudio no está abierto, no tiene esa voz o falla, TODO el reel se hace con Gonzalo (nunca se mezclan voces).
VS = os.environ.get("VOICESTUDIO_URL", "http://127.0.0.1:3900")

def vs_buscar(nombre):
    """Devuelve el id de la voz guardada en VoiceStudio cuyo nombre contiene `nombre`, o None."""
    try:
        with urllib.request.urlopen(VS + "/v1/audio/voices", timeout=15) as r:
            datos = json.load(r)
    except Exception as e:
        print("  VoiceStudio no responde:", e); return None
    encontrados = []
    def ver(x):
        if isinstance(x, dict):
            ident = next((x[k] for k in ("id", "voice_id", "profile_id", "voice") if isinstance(x.get(k), str)), None)
            rotulo = " ".join(str(x.get(k, "")) for k in ("name", "display_name", "title", "label", "id", "voice_id"))
            if ident and nombre.lower() in rotulo.lower(): encontrados.append(ident)
            for v in x.values(): ver(v)
        elif isinstance(x, list):
            for v in x: ver(v)
        elif isinstance(x, str) and nombre.lower() == x.lower(): encontrados.append(x)
    ver(datos)
    if not encontrados: print(f"  VoiceStudio está abierto, pero no encontré la voz «{nombre}»")
    return encontrados[0] if encontrados else None

def vs_tts(texto, salida, voz, velocidad):
    cuerpo = json.dumps({"model": "tts-1", "voice": voz, "input": texto, "response_format": "wav"}).encode()
    pet = urllib.request.Request(VS + "/v1/audio/speech", data=cuerpo, headers={"Content-Type": "application/json"})
    crudo = salida.with_suffix(".crudo.wav")
    with urllib.request.urlopen(pet, timeout=600) as r: crudo.write_bytes(r.read())
    # recorta silencios de los extremos y acelera sin cambiar el tono
    corte = "silenceremove=start_periods=1:start_threshold=-45dB"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(crudo), "-af",
                    f"{corte},areverse,{corte},areverse,atempo={velocidad}", "-ar", "24000", "-ac", "1", str(salida)], check=True)
    if not 0.4 < dur(salida) < 25: raise RuntimeError(f"audio con duración rara ({dur(salida):.1f} s)")

def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).decode().strip())

def tts(texto, salida, rate, prueba):
    if prueba:
        d = max(0.4, len(texto) / 15.0)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"sine=frequency=440:duration={d:.2f}",
                        "-ar", "24000", "-ac", "1", str(salida)], check=True)
        return
    for intento in range(3):
        r = subprocess.run([sys.executable, "-m", "edge_tts", "--voice", VOZ, f"--rate={rate}", "--text", texto,
                            "--write-media", str(salida)], capture_output=True, text=True)
        if r.returncode == 0 and salida.exists() and salida.stat().st_size > 1000:
            return
        print("  reintento voz:", r.stderr[-300:])
    raise SystemExit(f"No se pudo generar la voz para: {texto}")

def reel(cfg, prueba):
    nombre = cfg["nombre"]; print(f"== {nombre}")
    tmp = ROOT / "herramientas" / "out" / f"_voz_{nombre}"; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    video = ROOT / cfg["video"]; salida = ROOT / cfg["salida"]
    rate = cfg.get("rate", "+6%"); lead = cfg.get("lead_ms", 150) / 1000
    propia = {}
    if cfg.get("voz") and not prueba:
        ident = vs_buscar(cfg["voz"])
        if ident:
            try:
                for i, esc in enumerate(cfg["escenas"]):
                    if not esc["voz"].strip(): continue  # escena sin voz (cuenta regresiva, música)
                    f = tmp / f"p{i:02d}.wav"; vs_tts(esc["voz"], f, ident, cfg.get("velocidad", 1.0)); propia[i] = f
            except Exception as e:
                print("  VoiceStudio falló:", e); propia = {}
    print("  VOZ USADA:", cfg["voz"] + " (VoiceStudio)" if propia else "Gonzalo")
    t0 = 0.0; vf = []; voces = []; inicio_nuevo = 0.0
    for i, esc in enumerate(cfg["escenas"]):
        slot = esc["ms"] / 1000
        a, b = t0, t0 + slot; t0 = b
        if not esc["voz"].strip():  # escena sin voz: solo imagen y música
            vf.append(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS[s{i}]")
            print(f"  escena {i+1}: {slot:.1f}s, sin voz"); inicio_nuevo += slot; continue
        if propia: clip = propia[i]
        else: clip = tmp / f"v{i:02d}.mp3"; tts(esc["voz"], clip, rate, prueba)
        dclip = dur(clip)
        cola = esc.get("cola_ms", 350) / 1000
        extra = max(0.0, lead + dclip + cola - slot)
        vf.append(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS"
                  + (f",tpad=stop_mode=clone:stop_duration={extra:.3f}" if extra > 0 else "") + f"[s{i}]")
        voces.append((clip, inicio_nuevo + lead))
        print(f"  escena {i+1}: {slot:.1f}s, voz {dclip:.1f}s" + (f", +{extra:.1f}s" if extra else ""))
        inicio_nuevo += slot + extra
    total = inicio_nuevo
    n = len(cfg["escenas"])
    fc = vf + ["".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]"]
    ins = ["-i", str(video)]
    for k, (clip, t) in enumerate(voces):
        ins += ["-i", str(clip)]
        ms = int(t * 1000)
        fc.append(f"[{k+1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{k}]")
    fc.append("".join(f"[a{k}]" for k in range(len(voces))) + f"amix=inputs={len(voces)}:normalize=0,apad,atrim=0:{total:.3f},loudnorm=I=-15:TP=-1.5:LRA=11[voz]")
    m = len(voces) + 1
    ins += ["-ss", str(cfg.get("musica_desde", 5)), "-i", str(ROOT / cfg["musica"])]
    fo = max(0, total - 1.5)
    fc.append(f"[{m}:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{total:.3f},asetpts=PTS-STARTPTS,"
              f"loudnorm=I=-29:TP=-6:LRA=11,afade=t=in:d=0.4,afade=t=out:st={fo:.3f}:d=1.5[mus]")
    fc.append("[voz][mus]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]")
    salida.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", str(salida)], check=True)
    print(f"  listo: {salida.relative_to(ROOT)} ({dur(salida):.1f} s)")
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    cfgs = json.load(open(sys.argv[1], encoding="utf-8"))
    prueba = "--prueba" in sys.argv
    for c in cfgs:
        reel(c, prueba)
    print("TODO LISTO")
