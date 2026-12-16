#!/usr/bin/env python3
"""Tnie rolki 9:16 z pliku odcinka.
Wejście: PLIK (mp4), FILM (id YouTube), rolki/klipy.json.
Wyjście: wynik/<nr>.mp4, wynik/<nr>.jpg (kadr kontrolny), wynik/raport.txt
"""
import json, os, re, subprocess, difflib, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PLIK = os.environ["PLIK"]; FILM = os.environ["FILM"]
TYLKO = [x for x in os.environ.get("TYLKO", "").split(",") if x]
FONTY = os.environ.get("FONTY", "fonty")
ANTON = f"{FONTY}/Anton-Regular.ttf"; SANS = f"{FONTY}/SourceSans3.ttf"
LOGO = os.path.join(os.path.dirname(__file__), "logo.png")
W, H = 1080, 1920
os.makedirs("wynik", exist_ok=True)
raport = []

klipy = [k for k in json.load(open("rolki/klipy.json")) if k["film"] == FILM and (not TYLKO or str(k["nr"]) in TYLKO)]

# --- transkrypcja z czasami słów ---
cache = f"wynik/slowa_{FILM}.json"
if os.path.exists(cache):
    slowa = json.load(open(cache))
else:
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", PLIK, "-ac", "1", "-ar", "16000", "-f", "f32le", "audio.raw"], check=True)
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get("MODEL", "medium"), device="cpu", compute_type="int8")
    segs, _ = m.transcribe(__import__("numpy").fromfile("audio.raw", dtype="float32"), language="pl", word_timestamps=True, vad_filter=True, beam_size=1)
    slowa = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for s in segs for w in s.words]
    json.dump(slowa, open(cache, "w"), ensure_ascii=False)

def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c)).replace("ł", "l")
    return re.sub(r"[^a-z0-9 ]", "", t)

N = [norm(x["w"]) for x in slowa]

def znajdz(fraza, od=0):
    f = norm(fraza).split(); n = len(f); cel = " ".join(f)
    best = (0, None)
    for i in range(od, len(N) - n + 1):
        r = difflib.SequenceMatcher(None, " ".join(N[i:i + n]), cel).ratio()
        if r > best[0]: best = (r, i)
    return best[0], best[1], n

def font(p, s):
    f = ImageFont.truetype(p, s)
    if p == SANS:
        try: f.set_variation_by_axes([600])
        except Exception: pass
    return f

def zawin(d, tekst, f, maxw):
    linie, akt = [], ""
    for slowo in tekst.split():
        t = (akt + " " + slowo).strip()
        if d.textlength(t, font=f) <= maxw: akt = t
        else: linie.append(akt); akt = slowo
    if akt: linie.append(akt)
    return linie

def plansza(k, sciezka):
    im = Image.new("RGB", (W, H), "#0b0b0b"); d = ImageDraw.Draw(im)
    logo = Image.open(LOGO).convert("RGB").resize((520, 520)); im.paste(logo, ((W - 520) // 2, 330))
    y = 920
    for l in zawin(d, k["koniec"].upper(), font(ANTON, 84), 940):
        d.text((W // 2, y), l, font=font(ANTON, 84), fill="#ffc629", anchor="ma"); y += 104
    y += 40
    d.text((W // 2, y), "Cały odcinek na YouTube:", font=font(SANS, 54), fill="white", anchor="ma"); y += 72
    d.text((W // 2, y), "KTO TY JESTEŚ?", font=font(ANTON, 76), fill="white", anchor="ma"); y += 130
    d.rounded_rectangle((170, y, W - 170, y + 120), 60, fill="#ffc629")
    d.text((W // 2, y + 60), "ktotyjestes.eu", font=font(ANTON, 70), fill="#0b0b0b", anchor="mm")
    im.save(sciezka)

def nakladka(k, sciezka):
    """Przezroczysta warstwa: haczyk na górze + pasek marki."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = font(ANTON, 92); linie = zawin(d, k["haczyk"].upper(), f, 960)
    y = 300 - len(linie) * 55
    for l in linie:
        tw = d.textlength(l, font=f)
        d.rectangle(((W - tw) / 2 - 22, y - 8, (W + tw) / 2 + 22, y + 112), fill=(11, 11, 11, 235))
        d.text((W // 2, y), l, font=f, fill="#ffc629", anchor="ma"); y += 120
    d.text((W // 2, H - 150), "KTO TY JESTEŚ?  ·  ktotyjestes.eu", font=font(SANS, 44), fill=(255, 255, 255, 220), anchor="ma")
    im.save(sciezka)

def ass_czas(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def napisy(slowa_k, t0, sciezka):
    nag = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           "Style: N,Anton,96,&H00FFFFFF,&H00FFFFFF,&H000B0B0B,&H00000000,0,0,0,0,100,100,1,0,1,7,0,2,70,70,560,1\n\n"
           "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    linie = []
    grupa = []
    for w in slowa_k:
        grupa.append(w)
        if len(grupa) == 3 or re.search(r"[.,?!]$", w["w"]):
            linie.append(grupa); grupa = []
    if grupa: linie.append(grupa)
    out = []
    for i, g in enumerate(linie):
        s = g[0]["s"] - t0; e = (linie[i + 1][0]["s"] - t0) if i + 1 < len(linie) else g[-1]["e"] - t0 + 0.3
        tekst = " ".join(x["w"] for x in g).upper().strip(" ,.")
        out.append(f"Dialogue: 0,{ass_czas(max(s,0))},{ass_czas(e)},N,,0,0,0,,{tekst}")
    open(sciezka, "w").write(nag + "\n".join(out) + "\n")

for k in klipy:
    nr = k["nr"]
    r1, i1, _ = znajdz(k["od"]); r2, i2, n2 = znajdz(k["do"], i1 or 0)
    if i1 is None or i2 is None or r1 < 0.6 or r2 < 0.6:
        raport.append(f"{nr}: NIE ZNALEZIONO (od {r1:.2f}, do {r2:.2f})"); continue
    j2 = i2 + n2 - 1
    for q in range(i1, min(i1 + 3, j2)):
        if re.search(r"[.?!]$", slowa[q]["w"]): i1 = q + 1; break
    t0 = max(slowa[i1]["s"] - 0.15, 0); t1 = slowa[j2]["e"] + 0.45; dl = t1 - t0
    raport.append(f"{nr}: {t0:.1f}-{t1:.1f}s ({dl:.0f}s) dopasowanie {r1:.2f}/{r2:.2f} | " + " ".join(x["w"] for x in slowa[i1:j2 + 1]))
    napisy(slowa[i1:j2 + 1], t0, f"n{nr}.ass"); nakladka(k, f"o{nr}.png"); plansza(k, f"p{nr}.png")
    fc = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.25[bg];"
          f"[b]scale={W}:-2[fg];[bg][fg]overlay=0:(H-h)/2-60[v1];[v1][1:v]overlay=0:0[v2];[v2]ass=n{nr}.ass:fontsdir={FONTY},fps=30,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t0:.2f}", "-t", f"{dl:.2f}", "-i", PLIK, "-i", f"o{nr}.png",
                    "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2", f"c{nr}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-t", "3.5", "-i", f"p{nr}.png", "-f", "lavfi", "-t", "3.5",
                    "-i", "anullsrc=r=48000:cl=stereo", "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "21", "-c:a", "aac", "-b:a", "160k", f"e{nr}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"c{nr}.mp4", "-i", f"e{nr}.mp4", "-filter_complex",
                    "[0:v]setsar=1,fps=30[v0];[1:v]setsar=1,fps=30[v1];[0:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a0];[1:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "21", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", f"wynik/rolka-{nr}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "2", "-i", f"wynik/rolka-{nr}.mp4", "-frames:v", "1", "-vf", "scale=360:-2", f"wynik/kadr-{nr}.jpg"], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-sseof", "-1", "-i", f"wynik/rolka-{nr}.mp4", "-frames:v", "1", "-vf", "scale=360:-2", f"wynik/koniec-{nr}.jpg"], check=True)

open("wynik/raport.txt", "w").write("\n".join(raport) + "\n")
print("\n".join(raport))
