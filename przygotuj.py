#!/usr/bin/env python3
"""Przygotowuje pliki binarne strony przed wdrożeniem (uruchamia go automat na GitHubie).
- czcionki: kopiuje z pakietów npm @fontsource (pobranych wcześniej w kroku workflow),
- obrazy: z zrodla/logo.png i zrodla/zdjecie.jpg tworzy wszystkie rozmiary używane na stronie.
"""
import glob, os, shutil, sys
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
WWW = os.path.join(ROOT, "www")
FONTS = os.path.join(WWW, "assets", "fonts")
IMG = os.path.join(WWW, "assets", "img")
os.makedirs(FONTS, exist_ok=True)
os.makedirs(IMG, exist_ok=True)

# --- pliki serwera (w repozytorium bez kropki, żeby dało się je wgrać przez przeglądarkę)
import shutil as _sh
_sh.copy(os.path.join(WWW, "htaccess.txt"), os.path.join(WWW, ".htaccess"))
os.makedirs(os.path.join(WWW, "cache"), exist_ok=True)
open(os.path.join(WWW, "cache", ".htaccess"), "w").write("Require all denied\n")

# --- czcionki
wanted = ["anton-latin-400-normal.woff2", "anton-latin-ext-400-normal.woff2",
          "source-sans-3-latin-400-normal.woff2", "source-sans-3-latin-ext-400-normal.woff2",
          "source-sans-3-latin-700-normal.woff2", "source-sans-3-latin-ext-700-normal.woff2"]
for name in wanted:
    found = glob.glob(os.path.join(ROOT, "npm-fonts", "*", "files", name))
    if not found:
        sys.exit(f"Brak czcionki {name}")
    shutil.copy(found[0], os.path.join(FONTS, name))

# --- obrazy
def find(base):
    for ext in (".png", ".jpg", ".jpeg", ".webp", ".PNG", ".JPG", ".JPEG"):
        p = os.path.join(ROOT, "zrodla", base + ext)
        if os.path.exists(p):
            return p
    sys.exit(f"Brak pliku zrodla/{base}.png lub .jpg – wgraj go do repozytorium")

logo = Image.open(find("logo")).convert("RGB")
logo.save(os.path.join(IMG, "logo.png"), optimize=True)
for size, name in [(112, "logo-112.png"), (180, "apple-touch-icon.png"), (48, "favicon-48.png")]:
    logo.resize((size, size), Image.LANCZOS).save(os.path.join(IMG, name), optimize=True)

ph = Image.open(find("zdjecie")).convert("RGB")
if ph.width > 1600:
    ph = ph.resize((1600, round(ph.height * 1600 / ph.width)), Image.LANCZOS)
ph.save(os.path.join(IMG, "marek-scena.jpg"), quality=82, optimize=True, progressive=True)
ph.resize((800, round(ph.height * 800 / ph.width)), Image.LANCZOS).save(
    os.path.join(IMG, "marek-scena-800.jpg"), quality=80, optimize=True, progressive=True)

# portret 4:5 wycięty wokół prawej części zdjęcia (tam stoi Marek)
h = ph.height
w = round(h * 4 / 5)
cx = round(ph.width * 0.72)
left = max(0, min(ph.width - w, cx - w // 2))
ph.crop((left, 0, left + w, h)).save(os.path.join(IMG, "marek-portret.jpg"), quality=84, optimize=True, progressive=True)

# obrazek do udostępniania (Facebook, WhatsApp) 1200x630
og = ph.resize((1200, round(ph.height * 1200 / ph.width)), Image.LANCZOS)
top = max(0, (og.height - 630) // 2)
og = og.crop((0, top, 1200, top + 630)).convert("RGBA")
shade = Image.new("RGBA", og.size, (0, 0, 0, 0))
d = ImageDraw.Draw(shade)
for x in range(700):
    d.line([(x, 0), (x, 630)], fill=(11, 11, 11, int(235 * (1 - x / 700))))
og = Image.alpha_composite(og, shade).convert("RGB")
og.paste(logo.resize((300, 300), Image.LANCZOS), (80, 165))
og.save(os.path.join(IMG, "og.jpg"), quality=84)
print("Czcionki i obrazy gotowe")
