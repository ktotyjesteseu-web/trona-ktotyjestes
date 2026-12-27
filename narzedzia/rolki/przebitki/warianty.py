import cairocffi as cairo, numpy as np, cv2, math, random
W, H = 1654, 2339
GOLD = (0.88, 0.66, 0.0)
LOGO = cv2.imread('/home/claude/trona-ktotyjestes/zrodla/logo-oryginal-1024.png')[:, :, ::-1].astype(np.float32) / 255

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)
def arr(s):
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, [2, 1, 0]].astype(np.float32) / 255
def alpha(s):
    return np.ndarray((H, W, 4), np.uint8, s.get_data())[:, :, 3].astype(np.float32)[..., None] / 255
def glow(img, r):
    sm = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA); k = r // 4 * 2 + 1
    return cv2.resize(cv2.GaussianBlur(sm, (k, k), 0), (W, H))

class FillEach:
    def __init__(s, c): s.c = c
    def new_sub_path(s): s.c.fill(); s.c.new_sub_path()
    def __getattr__(s, k): return getattr(s.c, k)

def limb(c, x1, y1, x2, y2, w1, w2):
    dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    c.new_sub_path(); c.move_to(x1 + nx*w1, y1 + ny*w1); c.line_to(x2 + nx*w2, y2 + ny*w2)
    a = math.atan2(ny, nx); c.arc_negative(x2, y2, w2, a, a - math.pi)
    c.line_to(x1 - nx*w1, y1 - ny*w1); c.close_path()

def person(c, x, foot, h, hands=(), skirt=False, bottle=None):
    u = h / 100
    c.new_sub_path(); c.arc(x, foot - h + 7*u, 7*u, 0, 2*math.pi); c.close_path()
    st = foot - h + 16*u; sw = 11*u; hip = foot - 48*u
    c.new_sub_path(); c.move_to(x - 3*u, st - 2*u); c.line_to(x + 3*u, st - 2*u)
    c.curve_to(x + sw*0.7, st - u, x + sw, st, x + sw, st + 5*u)
    if skirt:
        c.curve_to(x + sw*0.75, st + 20*u, x + sw*0.7, hip - 8*u, x + sw*0.75, hip - 4*u)
        c.line_to(x + sw*1.15, hip + 16*u); c.line_to(x + 5*u, hip + 16*u)
    else:
        c.curve_to(x + sw*0.95, st + 20*u, x + sw*0.85, hip - 6*u, x + sw*0.8, hip)
    c.line_to(x + 6.5*u, foot - u); c.line_to(x + 1.5*u, foot - u); c.line_to(x, hip + 12*u)
    c.line_to(x - 1.5*u, foot - u); c.line_to(x - 6.5*u, foot - u)
    if skirt:
        c.line_to(x - 5*u, hip + 16*u); c.line_to(x - sw*1.15, hip + 16*u); c.line_to(x - sw*0.75, hip - 4*u)
        c.curve_to(x - sw*0.7, hip - 8*u, x - sw*0.75, st + 20*u, x - sw, st + 5*u)
    else:
        c.line_to(x - sw*0.8, hip); c.curve_to(x - sw*0.85, hip - 6*u, x - sw*0.95, st + 20*u, x - sw, st + 5*u)
    c.curve_to(x - sw, st, x - sw*0.7, st - u, x - 3*u, st - 2*u); c.close_path()
    for side, hx, hy in hands:
        sx = x + side*(sw - 2*u); sy = st + 3*u
        mx = (sx + hx) / 2 + side*4*u; my = (sy + hy) / 2 + 6*u
        limb(c, sx, sy, mx, my, 3.4*u, 3*u); limb(c, mx, my, hx, hy, 3*u, 2.7*u)
    if bottle:  # butelka w dłoni (x dłoni, y dłoni)
        bx, by = bottle
        c.new_sub_path(); c.rectangle(bx - 2*u, by - 16*u, 4*u, 8*u)
        c.new_sub_path(); c.rectangle(bx - 4.5*u, by - 9*u, 9*u, 22*u)

def bottle_path(c, cx, top, bot, bw, nw):
    nb = top + (bot - top) * 0.2; sh = top + (bot - top) * 0.36
    c.move_to(cx - nw - 14, top); c.line_to(cx + nw + 14, top)
    c.line_to(cx + nw + 14, top + 34); c.line_to(cx + nw, top + 46); c.line_to(cx + nw, nb)
    c.curve_to(cx + nw, nb + (sh-nb)*.55, cx + bw, sh - (sh-nb)*.45, cx + bw, sh)
    c.line_to(cx + bw, bot - 60); c.curve_to(cx + bw, bot - 10, cx + bw - 40, bot, cx + bw - 80, bot)
    c.line_to(cx - bw + 80, bot); c.curve_to(cx - bw + 40, bot, cx - bw, bot - 10, cx - bw, bot - 60)
    c.line_to(cx - bw, sh); c.curve_to(cx - bw, sh - (sh-nb)*.45, cx - nw, nb + (sh-nb)*.55, cx - nw, nb)
    c.line_to(cx - nw, top + 46); c.line_to(cx - nw - 14, top + 34); c.close_path()

def text_layer(items):
    s, c = surf()
    for (txt, y, size, font, rgb, bold, sp, *rest) in items:
        c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size)
        ws = [c.text_extents(ch)[4] for ch in txt]; tw = sum(ws) + sp*(len(txt)-1)
        x = rest[0] if rest else (W - tw) / 2
        for ch, w in zip(txt, ws):
            c.move_to(x, y); c.text_path(ch); x += w + sp
        c.set_source_rgb(*rgb); c.fill()
    return arr(s), alpha(s)

def over(img, layer, a):
    return img * (1 - a) + layer

def put_logo(img, x, y, size, mode="screen", ring=None):
    lg = cv2.resize(LOGO[120:900, 130:894], (size, size), interpolation=cv2.INTER_AREA)
    yy, xx = np.mgrid[0:size, 0:size]; r = size / 2
    m = np.clip((r - np.hypot(xx - r + .5, yy - r + .5)) / 2, 0, 1)[..., None]
    reg = img[y:y+size, x:x+size]
    if mode == "screen":
        img[y:y+size, x:x+size] = reg * (1 - m) + (1 - (1 - reg) * (1 - lg)) * m
    else:
        img[y:y+size, x:x+size] = reg * (1 - m) + lg * m
    if ring:
        s, c = surf(); c.arc(x + r, y + r, r, 0, 2*math.pi); c.set_source_rgb(*ring); c.set_line_width(6); c.stroke()
        img = over(img, arr(s), alpha(s))
    return img

def save(img, name):
    cv2.imwrite(name, (np.clip(img, 0, 1)[:, :, ::-1] * 255).astype(np.uint8))
    print(name)

def bg_radial(cx, cy, inner, outer):
    s, c = surf(); g = cairo.RadialGradient(cx, cy, 30, cx, cy, H*0.8)
    g.add_color_stop_rgb(0, *inner); g.add_color_stop_rgb(1, *outer); c.set_source(g); c.paint(); return arr(s)

def family_mask(draw):
    s, c = surf(); c.set_source_rgba(1, 1, 1, 1); draw(FillEach(c)); c.fill(); return alpha(s)
def ring_of(mask, k=11):
    m = (mask[:, :, 0] * 255).astype(np.uint8)
    return np.clip(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))).astype(np.float32)/255 - mask[:, :, 0], 0, 1)[..., None]

# =====================================================================  A: CIEŃ
# Ojciec z butelką, a jego cień na ścianie to gigantyczna butelka nad matką i dzieckiem
def wariant_cien():
    img = bg_radial(W*0.5, H*0.62, (0.16, 0.13, 0.08), (0.02, 0.02, 0.03))
    floor = 1980
    # cień-butelka na ścianie
    s, c = surf(); bottle_path(c, W*0.22 + 470, 720, floor, 470, 125)
    c.set_source_rgba(0, 0, 0, 0.92); c.fill(); sh = alpha(s)
    img = img * (1 - sh * 0.9)
    s, c = surf(); bottle_path(c, W*0.22 + 470, 720, floor, 470, 125); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
    edge = arr(s); img += glow(edge, 70) * 1.2 + glow(edge, 16) + edge
    # snop światła z prawej (lampa)
    # postacie: ojciec po lewej z butelką, matka z dzieckiem w środku cienia
    def fam(c):
        person(c, W*0.2, floor, 680, hands=[(-1, W*0.2 - 110, floor - 360)], bottle=(W*0.2 - 110, floor - 360))
        person(c, W*0.62, floor, 520, hands=[(1, W*0.62 + 105, floor - 248)], skirt=True)
        person(c, W*0.62 + 140, floor, 300, hands=[(-1, W*0.62 + 105, floor - 248)])
    m = family_mask(fam)
    img = img * (1 - m) + m * 0.015
    rg = ring_of(m, 13); img += glow(rg * np.array(GOLD, np.float32), 40) * 2.0 + rg * np.array(GOLD, np.float32)
    # podłoga
    s, c = surf(); c.rectangle(0, floor, W, 4); c.set_source_rgba(*GOLD, 0.6); c.fill(); fl = arr(s); img += glow(fl, 40) + fl
    t, a = text_layer([("ON PIJE.", 330, 250, "Anton", (0.97, 0.97, 0.97), False, 0),
                       ("CIEŃ PADA NA WSZYSTKICH.", 480, 104, "Anton", GOLD, False, 0)])
    img = over(img, t, a)
    t, a = text_layer([("Pije i nie chce się leczyć", 2140, 66, "Source Sans 3", (0.97, 0.97, 0.97), True, 0),
                       ("Co może zrobić rodzina", 2215, 50, "Source Sans 3", (0.8, 0.8, 0.82), False, 0)])
    img = over(img, t, a)
    img = put_logo(img, 1370, 2080, 220)
    t, a = text_layer([("MAREK ŚRODZIŃSKI", 2300, 34, "Source Sans 3", (0.85, 0.85, 0.87), True, 6)])
    return over(img, t, a)

# =====================================================================  B: ŻÓŁTA – CZARNA BUTELKA
# Jaskrawe żółte tło, wielka czarna butelka, w niej rodzina wycięta w żółtym świetle
def wariant_zolta():
    img = np.ones((H, W, 3), np.float32) * np.array((0.98, 0.78, 0.05), np.float32)
    s, c = surf(); bottle_path(c, W/2, 820, 2010, 420, 112); c.set_source_rgb(0.05, 0.05, 0.06); c.fill()
    img = over(img, arr(s), alpha(s))
    def fam(c):
        f = 1960
        person(c, W/2 - 170, f, 560, hands=[(-1, W/2 - 380, 1490), (1, W/2 - 55, f - 280)])
        person(c, W/2 + 170, f, 515, hands=[(1, W/2 + 380, 1530), (-1, W/2 + 55, f - 272)], skirt=True)
        person(c, W/2, f, 320, hands=[(-1, W/2 - 55, f - 276), (1, W/2 + 55, f - 268)])
    m = family_mask(fam)
    img = img * (1 - m) + m * np.array((0.98, 0.78, 0.05), np.float32)
    # odblaski szkła
    s, c = surf(); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(W/2 - 360, 1300); c.line_to(W/2 - 360, 1420); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(18); c.stroke()
    c.move_to(W/2 - 70, 880); c.line_to(W/2 - 70, 1020); c.set_line_width(12); c.stroke()
    img = over(img, arr(s), alpha(s))
    t, a = text_layer([("PIJE I NIE CHCE", 300, 200, "Anton", (0.05, 0.05, 0.06), False, 0),
                       ("SIĘ LECZYĆ", 530, 230, "Anton", (0.05, 0.05, 0.06), False, 0),
                       ("Co może zrobić rodzina", 650, 64, "Source Sans 3", (0.05, 0.05, 0.06), True, 0),
                       ("MAREK ŚRODZIŃSKI", 2195, 62, "Source Sans 3", (0.05, 0.05, 0.06), True, 10),
                       ("podcast KTO TY JESTEŚ?  ·  ebook dla bliskich", 2268, 40, "Source Sans 3", (0.15, 0.15, 0.15), False, 2)])
    img = over(img, t, a)
    return put_logo(img, 80, 2075, 190, mode="normal", ring=(0.05, 0.05, 0.06))

# =====================================================================  C: NEON – RODZINA W BUTELCE, MOCNIEJ
def wariant_neon():
    img = bg_radial(W/2, H*0.6, (0.13, 0.10, 0.06), (0.01, 0.01, 0.02))
    top, bot, bw, nw = 720, 2010, 400, 105
    s, c = surf(); bottle_path(c, W/2, top, bot, bw, nw); c.clip()
    LIQ = 1420
    g = cairo.LinearGradient(0, LIQ, 0, bot); g.add_color_stop_rgba(0, 1, .66, .05, .7); g.add_color_stop_rgba(1, .6, .25, 0, .9)
    c.move_to(0, LIQ)
    for i in range(0, W + 20, 20): c.line_to(i, LIQ + 10*math.sin(i/60))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source(g); c.fill()
    liq = arr(s); img += liq + glow(liq, 140) * 0.9
    f = bot - 30
    def fam(c):
        person(c, W/2 - 190, f, 620, hands=[(-1, W/2 - bw + 30, 1330), (1, W/2 - 62, f - 310)])
        person(c, W/2 + 185, f, 570, hands=[(1, W/2 + bw - 30, 1360), (-1, W/2 + 60, f - 300)], skirt=True)
        person(c, W/2, f, 360, hands=[(-1, W/2 - 62, f - 306), (1, W/2 + 60, f - 296)])
    m = family_mask(fam); img = img * (1 - m) + m * 0.02
    rg = ring_of(m) * np.array(GOLD, np.float32); img += glow(rg, 50) * 1.4 + rg
    # bąbelki ku górze, ostatni powietrze
    random.seed(3); s, c = surf()
    for _ in range(40):
        x = W/2 + random.uniform(-bw+30, bw-30); y = random.uniform(LIQ + 40, bot - 30)
        c.new_sub_path(); c.arc(x, y, random.uniform(4, 13), 0, 2*math.pi)
    c.set_source_rgba(1, .85, .4, .9); c.set_line_width(2.5); c.stroke(); b = arr(s); img += glow(b, 12) + b
    s, c = surf(); bottle_path(c, W/2, top, bot, bw, nw); c.set_source_rgb(.88, .9, .94); c.set_line_width(7); c.stroke()
    e = arr(s); img += glow(e, 90) * 1.3 + glow(e, 20) + e
    # korek – zamknięta butelka
    s, c = surf(); c.rectangle(W/2 - nw + 6, top - 90, 2*nw - 12, 110); c.set_source_rgb(.45, .3, .15); c.fill_preserve()
    c.set_source_rgb(*GOLD); c.set_line_width(4); c.stroke(); img = over(img, arr(s), alpha(s))
    t, a = text_layer([("PIJE I NIE CHCE", 250, 180, "Anton", (.97, .97, .97), False, 0)])
    img = over(img, t, a)
    t, a = text_layer([("SIĘ LECZYĆ", 455, 200, "Anton", GOLD, False, 0)])
    img = np.clip(img + glow(t, 60) * 1.0, 0, 9); img = over(img, t, a)
    t, a = text_layer([("Co może zrobić rodzina", 545, 58, "Source Sans 3", (.9, .9, .92), True, 0),
                       ("MAREK ŚRODZIŃSKI", 2175, 60, "Source Sans 3", (.96, .96, .97), True, 10),
                       ("podcast KTO TY JESTEŚ?  ·  ebook dla bliskich", 2245, 38, "Source Sans 3", (.7, .7, .74), False, 2)])
    img = over(img, t, a)
    return put_logo(img, 1380, 2060, 220)

# =====================================================================  D: CZARNO-BIAŁA, SZKŁO PĘKA OD ŚRODKA
def wariant_dziecko():
    img = bg_radial(W/2, H*0.55, (0.10, 0.10, 0.12), (0.0, 0.0, 0.0))
    top, bot, bw, nw = 560, 2080, 460, 120
    s, c = surf(); bottle_path(c, W/2, top, bot, bw, nw); c.set_source_rgb(.92, .93, .96); c.set_line_width(8); c.stroke()
    e = arr(s); img += glow(e, 80) + e
    # dziecko w środku, z dłonią przyłożoną do szkła
    f = bot - 40
    def ch(c):
        person(c, W/2 + 60, f, 470, hands=[(-1, W/2 - bw + 30, 1640), (1, W/2 + 160, f - 190)])
    m = family_mask(ch); img = img * (1 - m) + m * 0.01
    rg = ring_of(m, 13) * np.array(GOLD, np.float32); img += glow(rg, 60) * 1.6 + glow(rg, 14) + rg
    # pęknięcia od dłoni
    random.seed(11); s, c = surf(); hx, hy = W/2 - bw + 4, 1640
    def crack(x, y, ang, L, depth):
        if depth == 0 or L < 12: return
        x2, y2 = x + math.cos(ang)*L, y + math.sin(ang)*L
        c.move_to(x, y); c.line_to(x2, y2)
        crack(x2, y2, ang + random.uniform(-.5, .5), L*0.7, depth-1)
        if random.random() < .5: crack(x2, y2, ang + random.choice((-1, 1))*random.uniform(.5, 1.0), L*0.5, depth-1)
    for i in range(10):
        a = -1.4 + i * 0.31 + random.uniform(-.1, .1)
        crack(hx, hy, a, random.uniform(70, 120), 4)
    c.new_sub_path(); c.arc(hx, hy, 34, 0, 2*math.pi)
    c.set_source_rgba(1, 1, 1, .9); c.set_line_width(3); c.stroke(); cr = arr(s); img += glow(cr, 16) + cr
    t, a = text_layer([("PIJE I NIE CHCE", 260, 190, "Anton", (.97, .97, .97), False, 0)]); img = over(img, t, a)
    t, a = text_layer([("SIĘ LECZYĆ", 470, 215, "Anton", GOLD, False, 0)]); img += glow(t, 60); img = over(img, t, a)
    t, a = text_layer([("Co może zrobić rodzina", 2200, 64, "Source Sans 3", (.95, .95, .96), True, 0),
                       ("MAREK ŚRODZIŃSKI  ·  podcast KTO TY JESTEŚ?", 2275, 38, "Source Sans 3", (.7, .7, .74), True, 4)])
    img = over(img, t, a)
    return put_logo(img, 90, 2060, 190)

if __name__ == "__main__":
  for fn, name in ((wariant_neon, "wA-neon.png"), (wariant_zolta, "wB-zolta.png"), (wariant_cien, "wC-cien.png"), (wariant_dziecko, "wD-dziecko.png")):
      save(fn(), name)
