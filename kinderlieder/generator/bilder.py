"""Bilder (Icons), die passend zum Liedtext eingeblendet werden. Alle mit Pillow gezeichnet.

bild_sprite(typ, groesse, farbe, t) -> RGBA-Bild (groesse x groesse), t = Zeit für Animationen.
"""
import math
import random

from PIL import Image, ImageDraw

from grafik import ellipse_poly, rgb, mischen, schrift, sonne as sonne_sprite

LINIE = (60, 45, 50, 255)
WEISS = (255, 255, 255, 255)

ANIMIERT = {"feuerwehr", "meer", "fisch", "wecker", "zaehneputzen", "sterne", "kueken", "mond", "bett", "himmel"}


class Zeichner:
    def __init__(self, groesse):
        self.S = groesse * 2
        self.u = self.S / 100.0
        self.img = Image.new("RGBA", (self.S, self.S), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.lw = max(2, int(1.4 * self.u))

    def P(self, x, y):
        return (x * self.u, y * self.u)

    def ell(self, cx, cy, rx, ry, fill, outline=LINIE, winkel=0.0, breite=None):
        pts = [self.P(x, y) for x, y in ellipse_poly(cx, cy, rx, ry, winkel)]
        self.d.polygon(pts, fill=fill, outline=outline, width=(breite or self.lw) if outline else 0)

    def poly(self, pts, fill, outline=LINIE):
        self.d.polygon([self.P(x, y) for x, y in pts], fill=fill, outline=outline,
                       width=self.lw if outline else 0)

    def rrect(self, x0, y0, x1, y1, r, fill, outline=LINIE):
        self.d.rounded_rectangle([self.P(x0, y0), self.P(x1, y1)], radius=r * self.u, fill=fill,
                                 outline=outline, width=self.lw if outline else 0)

    def linie(self, pts, farbe=LINIE, breite=1.4):
        self.d.line([self.P(x, y) for x, y in pts], fill=farbe, width=max(1, int(breite * self.u)), joint="curve")

    def stern(self, cx, cy, r, fill, zacken=5, innen=0.45, drehung=-90):
        pts = []
        for i in range(zacken * 2):
            rr = r if i % 2 == 0 else r * innen
            a = math.radians(drehung + i * 180 / zacken)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        self.poly(pts, fill, outline=None)

    def fertig(self):
        return self.img.resize((self.S // 2, self.S // 2), Image.LANCZOS)


# --------------------------------------------------------------------------

def _blume(z, f, t):
    z.linie([(50, 52), (50, 98)], (60, 150, 60, 255), 4)
    z.ell(62, 80, 11, 4.5, (80, 175, 70, 255), outline=None, winkel=-30)
    dunkel = mischen(f, (0, 0, 0, 255), 0.25)
    for i in range(6):
        a = 2 * math.pi * i / 6
        z.ell(50 + math.cos(a) * 16, 36 + math.sin(a) * 16, 13, 9.5, f, outline=dunkel, winkel=math.degrees(a))
    z.ell(50, 36, 10, 10, (255, 220, 70, 255), outline=(220, 160, 30, 255))
    for sx in (-1, 1):
        z.ell(50 + sx * 3.5, 34, 1.3, 1.8, LINIE, outline=None)
    z.d.arc([z.P(45, 35), z.P(55, 41)], 20, 160, fill=LINIE, width=z.lw)


def _erdbeere(z, f, t):
    rot = (229, 57, 53, 255)
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        x, y = math.cos(a), math.sin(a)
        breite = 30 * (1 - 0.35 * max(0, y))
        pts.append((50 + breite * x, 55 + 32 * y * (1.15 if y > 0 else 0.8)))
    z.poly(pts, rot)
    rng = random.Random(4)
    for _ in range(14):
        x, y = rng.uniform(32, 68), rng.uniform(42, 78)
        if abs(x - 50) < 30 * (1 - 0.35 * max(0, (y - 55) / 32)) - 5:
            z.ell(x, y, 1.4, 2.2, (255, 235, 120, 255), outline=None)
    for i in range(5):
        a = math.radians(-90 + (i - 2) * 38)
        z.ell(50 + math.cos(a) * 9, 31 + math.sin(a) * 4 + 3, 9, 3.5, (70, 170, 70, 255), winkel=math.degrees(a))
    z.linie([(50, 28), (52, 16)], (70, 140, 60, 255), 2.5)
    for sx in (-1, 1):
        z.ell(50 + sx * 8, 52, 2, 2.6, LINIE, outline=None)
    z.d.arc([z.P(44, 56), z.P(56, 64)], 20, 160, fill=LINIE, width=z.lw)


def _feuerwehr(z, f, t):
    rot = (220, 40, 40, 255)
    z.rrect(8, 44, 70, 76, 3, rot)
    z.rrect(62, 34, 92, 76, 4, rot)
    z.rrect(68, 39, 86, 52, 2, (170, 220, 255, 255))
    z.rrect(8, 62, 92, 66, 0, WEISS, outline=None)
    # Leiter
    z.linie([(12, 38), (60, 38)], (190, 190, 200, 255), 2)
    z.linie([(12, 32), (60, 32)], (190, 190, 200, 255), 2)
    for x in range(14, 60, 7):
        z.linie([(x, 32), (x, 38)], (190, 190, 200, 255), 1.5)
    z.linie([(20, 38), (20, 44)], LINIE, 1.5)
    z.linie([(54, 38), (54, 44)], LINIE, 1.5)
    # Blaulicht (blinkt)
    an = int(t * 5) % 2 == 0
    z.rrect(72, 26, 82, 34, 2, (60, 140, 255, 255) if an else (170, 200, 240, 255))
    if an:
        for a in (-40, 0, 40):
            r = math.radians(-90 + a)
            z.linie([(77 + math.cos(r) * 8, 30 + math.sin(r) * 8), (77 + math.cos(r) * 14, 30 + math.sin(r) * 14)],
                    (60, 140, 255, 255), 1.6)
    for x in (26, 74):
        z.ell(x, 78, 9, 9, (50, 50, 60, 255))
        z.ell(x, 78, 3.5, 3.5, (200, 200, 210, 255), outline=None)


def _banane(z, f, t):
    gelb = (253, 216, 53, 255)
    aussen = [(50 + 36 * math.cos(math.radians(a)), 30 + 36 * math.sin(math.radians(a))) for a in range(15, 166, 5)]
    innen = [(50 + 31 * math.cos(math.radians(a)), 20 + 31 * math.sin(math.radians(a))) for a in range(160, 19, -5)]
    z.poly(aussen + innen, gelb)
    z.linie([(50 + 33 * math.cos(math.radians(a)), 26 + 33 * math.sin(math.radians(a))) for a in range(40, 141, 10)],
            (230, 180, 40, 255), 1.2)
    z.ell(aussen[0][0], aussen[0][1] - 2, 3, 3, (120, 80, 30, 255), outline=None)
    z.ell(aussen[-1][0], aussen[-1][1] - 2, 3, 3, (120, 80, 30, 255), outline=None)
    for sx in (-1, 1):
        z.ell(50 + sx * 7, 55, 1.8, 2.4, LINIE, outline=None)
    z.d.arc([z.P(45, 56), z.P(55, 62)], 20, 160, fill=LINIE, width=z.lw)


def _kueken(z, f, t):
    gelb = (255, 214, 64, 255)
    hops = abs(math.sin(t * 6)) * 4
    z.linie([(42, 86), (40, 94)], (240, 140, 30, 255), 2)
    z.linie([(58, 86), (60, 94)], (240, 140, 30, 255), 2)
    z.ell(50, 64 - hops, 28, 24, gelb)
    z.ell(50, 36 - hops, 19, 18, gelb)
    z.ell(30, 62 - hops, 7, 12, gelb, winkel=30 + math.sin(t * 12) * 15)
    z.ell(70, 62 - hops, 7, 12, gelb, winkel=-30 - math.sin(t * 12) * 15)
    for sx in (-1, 1):
        z.ell(50 + sx * 7, 33 - hops, 2.4, 3, LINIE, outline=None)
        z.ell(50 + sx * 12, 40 - hops, 3, 2, (255, 140, 160, 160), outline=None)
    offen = int(t * 4) % 2
    z.poly([(45, 40 - hops), (55, 40 - hops), (50, 46 + offen * 3 - hops)], (245, 140, 30, 255))
    z.linie([(50, 18 - hops), (47, 12 - hops)], (230, 180, 40, 255), 1.6)
    z.linie([(50, 18 - hops), (54, 12 - hops)], (230, 180, 40, 255), 1.6)


def _himmel(z, f, t):
    x = 50 + math.sin(t * 0.8) * 4
    for cx, cy, r in [(x - 14, 52, 13), (x, 44, 17), (x + 15, 50, 13), (x, 56, 12)]:
        z.ell(cx, cy, r * 1.15, r, WEISS, outline=None)
    for k, (bx, by) in enumerate([(24, 26), (76, 30), (70, 74)]):
        s = 1 + 0.3 * math.sin(t * 3 + k)
        z.ell(bx + math.sin(t + k) * 3, by, 5 * s, 2.5 * s, (255, 255, 255, 180), outline=None)


def _meer(z, f, t):
    for k, (farbe, y0) in enumerate([((100, 181, 246, 255), 44), ((30, 136, 229, 255), 56), ((21, 101, 192, 255), 70)]):
        pts = [(0, 100), (0, y0)]
        for i in range(41):
            x = i * 2.5
            pts.append((x, y0 + 4 * math.sin(x / 8 + t * (2.5 + k) + k)))
        pts.append((100, 100))
        z.poly(pts, farbe, outline=None)
        for i in range(0, 41, 8):
            x = i * 2.5 + 3
            z.ell(x, y0 + 4 * math.sin(x / 8 + t * (2.5 + k) + k) + 1, 3, 1.2, (255, 255, 255, 200), outline=None)
    z.ell(78, 22, 9, 9, (255, 214, 64, 255), outline=None)


def _fisch(z, f, t):
    farbe = (255, 152, 0, 255) if f is None else f
    w = math.sin(t * 7) * 6
    dy = math.sin(t * 2) * 3
    z.poly([(72, 50 + dy), (92, 34 + dy + w), (90, 66 + dy + w)], farbe)
    z.ell(48, 50 + dy, 28, 18, farbe)
    z.ell(48, 34 + dy, 9, 5, mischen(farbe, (0, 0, 0, 255), 0.15), winkel=-15)
    for x in (52, 60):
        z.linie([(x, 38 + dy), (x - 4, 50 + dy), (x, 62 + dy)], mischen(farbe, (0, 0, 0, 255), 0.25), 1.2)
    z.ell(32, 46 + dy, 5, 5.5, WEISS)
    z.ell(31, 47 + dy, 2.5, 3, LINIE, outline=None)
    z.d.arc([z.P(22, 50 + dy), z.P(30, 58 + dy)], 20, 160, fill=LINIE, width=z.lw)
    for k in range(3):
        alt = (t * 0.8 + k / 3) % 1
        z.ell(16 - k * 2, 40 + dy - alt * 35, 2 + k, 2 + k, (180, 225, 255, 220), outline=(120, 180, 230, 255), breite=2)


def _wecker(z, f, t):
    w = math.sin(t * 45) * 2.5
    rot = (229, 57, 53, 255)
    for sx in (-1, 1):
        z.ell(50 + sx * 20 + w, 24, 9, 7, (200, 200, 210, 255), winkel=sx * 30)
        z.linie([(50 + sx * 18 + w, 76), (50 + sx * 24 + w, 88)], LINIE, 2.5)
    z.ell(50 + w, 54, 29, 29, rot)
    z.ell(50 + w, 54, 22, 22, WEISS)
    for i in range(12):
        a = 2 * math.pi * i / 12
        z.ell(50 + w + math.cos(a) * 18, 54 + math.sin(a) * 18, 1, 1, LINIE, outline=None)
    z.linie([(50 + w, 54), (50 + w, 40)], LINIE, 2.2)
    z.linie([(50 + w, 54), (60 + w, 58)], LINIE, 2.2)
    for sx in (-1, 1):
        for k in range(2):
            r = 34 + k * 7
            a0 = 200 if sx < 0 else -20
            z.d.arc([z.P(50 - r, 54 - r), z.P(50 + r, 54 + r)], a0 - 15, a0 + 15, fill=(255, 160, 0, 255),
                    width=z.lw)


def _zahnbuerste_zeichnen(z, x, y, winkel, laenge=60, farbe=(33, 150, 243, 255)):
    """Zahnbürste mit Kopf bei (x, y), Griff zeigt in Richtung 'winkel'."""
    c, s = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))

    def R(px, py):
        return (x + px * c - py * s, y + px * s + py * c)
    z.poly([R(0, -4), R(laenge, -3), R(laenge, 3), R(0, 4)], farbe)
    z.poly([R(-2, -6), R(20, -6), R(20, 4), R(-2, 4)], WEISS)
    for k in range(6):
        px = 0 + k * 3.4
        z.poly([R(px, -6), R(px + 2.6, -6), R(px + 2.6, -16), R(px, -16)], (130, 210, 255, 255), outline=None)


def _zahnbuerste(z, f, t):
    _zahnbuerste_zeichnen(z, 20, 60, -30, 70, (33, 150, 243, 255) if f is None else f)
    for k in range(4):
        a = t * 2 + k * 1.6
        z.stern(70 + math.cos(a) * 18, 30 + math.sin(a) * 10, 4, (255, 230, 90, 255))


def _zahnpasta(z, f, t):
    z.rrect(12, 44, 64, 68, 6, WEISS)
    z.rrect(16, 50, 60, 54, 0, (229, 57, 53, 255), outline=None)
    z.rrect(16, 57, 60, 61, 0, (33, 150, 243, 255), outline=None)
    z.poly([(6, 40), (14, 44), (14, 68), (6, 72)], (220, 220, 230, 255))
    z.rrect(64, 49, 76, 63, 2, (33, 150, 243, 255))
    raus = min(1.0, (t % 3) / 1.2)
    for k in range(int(1 + raus * 4)):
        z.ell(80 + k * 4, 56 - k * 1.5, 5, 4.5, WEISS if k % 2 == 0 else (130, 210, 255, 255), outline=(150, 190, 220, 255))


def _zaehneputzen(z, f, t):
    # Mund
    z.ell(50, 52, 42, 30, (240, 110, 130, 255))
    z.ell(50, 52, 35, 23, (140, 30, 50, 255), outline=None)
    z.ell(50, 66, 18, 7, (240, 120, 140, 255), outline=None)
    sauber = min(1.0, (t % 4) / 3)
    zahnfarbe = mischen((235, 225, 190, 255), WEISS, sauber)
    for i in range(6):
        x = 22 + i * 9.6
        z.rrect(x, 31, x + 8.6, 44 - abs(i - 2.5) * 0.8, 3, zahnfarbe, outline=(190, 180, 170, 255))
        z.rrect(x + 1, 60 + abs(i - 2.5) * 0.8, x + 8.6, 72, 3, zahnfarbe, outline=(190, 180, 170, 255))
    # Schaum
    rng = random.Random(int(t * 8))
    bx = 50 + 20 * math.sin(t * 13)
    for _ in range(9):
        z.ell(bx + rng.uniform(-14, 14), rng.uniform(34, 70), rng.uniform(2, 4.5), rng.uniform(2, 4.5),
              (255, 255, 255, 235), outline=(200, 220, 240, 255), breite=2)
    _zahnbuerste_zeichnen(z, bx - 6, 50, 0, 70)
    # Glitzern
    if sauber > 0.6:
        for k in range(3):
            a = t * 3 + k * 2.1
            z.stern(28 + k * 22, 22 + 4 * math.sin(a), 5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 235, 90, 255))


def _mond(z, f, t):
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([z.P(18, 18), z.P(82, 82)], fill=(255, 224, 102, 255))
    d.ellipse([z.P(36, 8), z.P(96, 68)], fill=(0, 0, 0, 0))
    z.img.alpha_composite(lay)
    z.d.arc([z.P(26, 46), z.P(36, 52)], 200, 340, fill=LINIE, width=z.lw)
    z.d.arc([z.P(26, 56), z.P(40, 64)], 20, 160, fill=LINIE, width=z.lw)
    for k in range(3):
        alt = (t * 0.5 + k / 3) % 1
        fnt = schrift(z.S * (0.07 + 0.03 * k))
        z.d.text(z.P(62 + k * 9 + alt * 4, 50 - k * 12 - alt * 8), "z", font=fnt,
                 fill=(255, 255, 255, int(255 * (1 - alt))))


def _bett(z, f, t):
    braun = (161, 110, 70, 255)
    z.rrect(8, 36, 16, 86, 2, braun)
    z.rrect(84, 52, 92, 86, 2, braun)
    z.rrect(12, 62, 88, 74, 2, braun)
    z.rrect(18, 48, 40, 60, 5, WEISS)
    # schlafender Bär
    z.ell(32, 44, 4, 4, (176, 122, 79, 255))
    z.ell(44, 44, 4, 4, (176, 122, 79, 255))
    z.ell(38, 52, 10, 9, (176, 122, 79, 255))
    z.d.arc([z.P(32, 50), z.P(37, 54)], 200, 340, fill=LINIE, width=z.lw)
    z.d.arc([z.P(39, 50), z.P(44, 54)], 200, 340, fill=LINIE, width=z.lw)
    z.rrect(40, 52, 86, 66, 4, (66, 133, 244, 255))
    for x in range(46, 84, 9):
        z.stern(x, 59, 2.6, (255, 230, 90, 255))
    atem = 0.5 + 0.5 * math.sin(t * 2)
    fnt = schrift(z.S * (0.08 + 0.03 * atem))
    z.d.text(z.P(55, 18 + 4 * (1 - atem)), "Z z z", font=fnt, fill=(120, 140, 255, 255))


def _sterne(z, f, t):
    for k, (x, y, r) in enumerate([(30, 30, 14), (68, 26, 10), (56, 62, 16), (24, 72, 8), (82, 70, 9)]):
        s = 0.75 + 0.25 * math.sin(t * 3 + k * 1.3)
        z.stern(x, y, r * s, (255, 224, 102, 255), drehung=-90 + k * 7)


def _moehre(z, f, t, x=50, y=50, s=1.0, winkel=-25):
    c, si = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))

    def R(px, py):
        return (x + (px * c - py * si) * s, y + (px * si + py * c) * s)
    z.poly([R(-34, -13), R(-34, 13), R(34, 0)], (255, 140, 30, 255))
    for px in (-20, -6, 8):
        z.linie([R(px, -6 + (px + 20) * 0.12), R(px + 5, -3 + (px + 20) * 0.12)], (200, 100, 20, 255), 1.2 * s)
    for a in (-35, 0, 35):
        r = math.radians(a)
        z.ell(*R(-34 - 8 * math.cos(r), 8 * math.sin(r)), 9 * s, 3 * s, (70, 170, 70, 255),
              winkel=winkel + 180 + a)


ZEICHNER = {"blume": _blume, "erdbeere": _erdbeere, "feuerwehr": _feuerwehr, "banane": _banane,
            "kueken": _kueken, "himmel": _himmel, "meer": _meer, "fisch": _fisch, "wecker": _wecker,
            "zahnbuerste": _zahnbuerste, "zahnpasta": _zahnpasta, "zaehneputzen": _zaehneputzen,
            "mond": _mond, "bett": _bett, "sterne": _sterne,
            "moehre": lambda z, f, t: _moehre(z, f, t, x=56, y=48, s=0.95, winkel=-45)}  # schräg und etwas kleiner, damit nichts abgeschnitten wird

HINTERGRUND = {"himmel": (100, 181, 246, 255), "meer": (187, 222, 251, 255), "mond": (40, 53, 107, 255),
               "sterne": (40, 53, 107, 255), "bett": (225, 230, 255, 255)}


HAUT = (242, 199, 165, 255)
HAUT_LINIE = (150, 100, 70, 255)


def _hand(z, cx, cy, winkel, spiegel=1, g=1.35):
    """Einfache Kinderhand (Handfläche + 4 Finger + Daumen)."""
    c, s_ = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))

    def R(px, py):
        px *= spiegel * g
        py *= g
        return (cx + px * c - py * s_, cy + px * s_ + py * c)

    def fl(fx, fy, rx, ry, w):
        pts = [R(x, y) for x, y in ellipse_poly(fx, fy, rx, ry, w * spiegel)]
        z.poly(pts, HAUT, outline=HAUT_LINIE)
    for dx, fy, l, w in [(-8.5, -16, 8, -8), (-2.8, -18.5, 9.5, -2), (3, -18, 9, 3), (8.5, -15, 7, 9)]:
        fl(dx, fy, 3.2, l, w)
    fl(-13, -2, 3.4, 7.5, -55)
    fl(0, -2, 12.5, 11.5, 0)


def _blasen(z, t, anzahl=8, bereich=(15, 85, 20, 80), seed=2):
    rng = random.Random(seed)
    for k in range(anzahl):
        x0 = rng.uniform(bereich[0], bereich[1])
        r = rng.uniform(3, 7)
        ph = (t * rng.uniform(0.25, 0.5) + rng.random()) % 1
        y = bereich[3] - ph * (bereich[3] - bereich[2])
        x = x0 + math.sin(t * 2 + k) * 3
        z.ell(x, y, r, r, (200, 235, 255, 110), outline=(120, 190, 240, 255), breite=2)
        z.ell(x - r * 0.35, y - r * 0.35, r * 0.25, r * 0.25, (255, 255, 255, 230), outline=None)


def _haende(z, f, t):
    reib = math.sin(t * 9) * 5
    _hand(z, 42 + reib, 58, -20, 1)
    _hand(z, 58 - reib, 60, 20, -1)
    rng = random.Random(int(t * 6))
    for _ in range(10):
        x, y = rng.uniform(32, 68), rng.uniform(48, 72)
        r = rng.uniform(2.5, 5)
        z.ell(x, y, r, r, (255, 255, 255, 235), outline=(190, 215, 240, 255), breite=2)
    _blasen(z, t, 6, (20, 80, 10, 45))


def _wasserhahn(z, f, t):
    grau, dunkel = (176, 190, 197, 255), (120, 135, 145, 255)
    z.rrect(16, 32, 36, 50, 3, grau, outline=dunkel)
    z.rrect(34, 36, 62, 46, 4, grau, outline=dunkel)
    z.rrect(54, 36, 66, 54, 4, grau, outline=dunkel)
    z.rrect(22, 22, 30, 32, 2, (229, 57, 53, 255))
    z.rrect(16, 19, 36, 23, 2, (229, 57, 53, 255))
    # Wasserstrahl
    z.rrect(56.5, 54, 63.5, 82, 3, (100, 181, 246, 230), outline=None)
    for k in range(6):
        y = 54 + ((t * 60 + k * 7) % 28)
        z.ell(60, y, 1.6, 3, (255, 255, 255, 200), outline=None)
    # Becken und Spritzer
    z.ell(60, 86, 26, 6, (144, 202, 249, 255), outline=(100, 160, 220, 255))
    for k in range(5):
        ph = (t * 2.5 + k / 5) % 1
        a = math.radians(200 + k * 35)
        z.ell(60 + math.cos(a) * ph * 18, 84 - math.sin(math.radians(60 + k * 15)) * ph * 14 * (1 - ph) * 2,
              2, 2, (100, 181, 246, 255), outline=None)


def _seife(z, f, t):
    _blasen(z, t, 9, (15, 85, 8, 55), seed=5)
    z.rrect(20, 52, 80, 82, 12, (244, 143, 177, 255), outline=(194, 84, 120, 255))
    z.rrect(26, 56, 74, 64, 4, (248, 187, 208, 255), outline=None)
    fnt = schrift(z.S * 0.1)
    z.d.text(z.P(31, 64), "SEIFE", font=fnt, fill=(255, 255, 255, 255))
    for x in (38, 62):
        z.ell(x, 50, 6, 5, WEISS, outline=(190, 215, 240, 255), breite=2)


def _handtuch(z, f, t):
    blau = (66, 165, 245, 255)
    z.linie([(12, 20), (88, 20)], (150, 110, 80, 255), 3)
    w = math.sin(t * 2) * 2
    z.poly([(22, 20), (78, 20), (80 + w, 86), (20 + w, 86)], blau, outline=(30, 110, 190, 255))
    for y in (68, 74):
        z.poly([(21 + w * (y - 20) / 66, y), (79 + w * (y - 20) / 66, y), (79.3 + w * (y - 20) / 66, y + 3),
                (20.7 + w * (y - 20) / 66, y + 3)], WEISS, outline=None)
    z.ell(50, 44, 9, 9, WEISS, outline=None)
    z.stern(50, 44, 6, (255, 214, 64, 255))
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(30 + k * 20, 12 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


ZEICHNER.update({"haende": _haende, "wasserhahn": _wasserhahn, "seife": _seife, "handtuch": _handtuch})
ANIMIERT.update({"haende", "wasserhahn", "seife", "handtuch"})
HINTERGRUND.update({"wasserhahn": (227, 242, 253, 255)})


REGENBOGEN = [(229, 57, 53, 255), (251, 140, 0, 255), (253, 216, 53, 255), (67, 160, 71, 255),
              (30, 136, 229, 255), (142, 36, 170, 255)]


def _regenbogen(z, f, t):
    for k, farbe in enumerate(REGENBOGEN):
        r = 40 - k * 5
        z.d.arc([z.P(50 - r, 72 - r), z.P(50 + r, 72 + r)], 180, 360, fill=farbe, width=int(5.2 * z.u))
    for cx in (16, 84):
        x = cx + math.sin(t * 1.2) * 1.5
        for dx, dy, r in ((-7, 0, 7), (0, -4, 9), (8, 0, 7), (0, 3, 7)):
            z.ell(x + dx, 72 + dy, r * 1.15, r, WEISS, outline=None)
    for k in range(4):
        a = t * 2.5 + k * 1.7
        z.stern(26 + k * 16, 18 + 6 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _blatt(z, f, t):
    gruen, dunkel = (67, 160, 71, 255), (46, 125, 50, 255)
    w = math.sin(t * 2) * 6
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((50 + 26 * math.sin(math.pi * u), 14 + 68 * u))
    for i in range(41):
        u = 1 - i / 40
        pts.append((50 - 26 * math.sin(math.pi * u), 14 + 68 * u))
    c, s_ = math.cos(math.radians(w)), math.sin(math.radians(w))
    pts = [(50 + (x - 50) * c - (y - 50) * s_, 50 + (x - 50) * s_ + (y - 50) * c) for x, y in pts]
    z.poly(pts, gruen, outline=dunkel)
    def R(x, y):
        return (50 + (x - 50) * c - (y - 50) * s_, 50 + (x - 50) * s_ + (y - 50) * c)
    z.linie([R(50, 16), R(50, 92)], dunkel, 1.6)
    for y in (30, 44, 58, 70):
        z.linie([R(50, y + 6), R(36, y)], dunkel, 1.2)
        z.linie([R(50, y + 6), R(64, y)], dunkel, 1.2)
    _ = f


def _frosch(z, f, t):
    gruen, hell, linie = (124, 201, 107, 255), (216, 245, 198, 255), (47, 90, 38, 255)
    quak = max(0.0, math.sin(t * 5)) ** 3
    z.ell(50, 64, 34, 24, gruen, outline=linie)
    z.ell(50, 74, 22, 12, hell, outline=None)
    for sx in (-1, 1):
        z.ell(50 + sx * 17, 36, 12, 12, gruen, outline=linie)
        z.ell(50 + sx * 17, 36, 8, 8.5, WEISS, outline=None)
        z.ell(50 + sx * 17 + 1, 37, 4.2, 5, LINIE, outline=None)
        z.ell(50 + sx * 17, 35, 1.5, 1.5, WEISS, outline=None)
        z.ell(50 + sx * 26, 58, 4.5, 2.8, (255, 140, 160, 140), outline=None)
    if quak > 0.2:
        z.ell(50, 70 + quak * 4, 12 * quak + 4, 9 * quak + 3, (255, 182, 193, 230), outline=(200, 110, 130, 255))
    z.d.arc([z.P(32, 50), z.P(68, 66)], 20, 160, fill=linie, width=z.lw + 1)
    fnt = schrift(z.S * 0.1)
    if quak > 0.3:
        z.d.text(z.P(37, 8), "Quak!", font=fnt, fill=(46, 125, 50, 255))


def _traube(z, f, t):
    lila, dunkel = (142, 36, 170, 255), (90, 20, 110, 255)
    z.linie([(50, 22), (54, 10)], (110, 80, 50, 255), 2.5)
    z.ell(64, 18, 11, 6, (67, 160, 71, 255), outline=(46, 125, 50, 255), winkel=-20)
    reihen = [(30, [38, 50, 62]), (41, [32, 44, 56, 68]), (52, [38, 50, 62]), (63, [44, 56]), (73, [50])]
    for y, xs in reihen:
        for x in xs:
            z.ell(x, y, 7, 7, lila, outline=dunkel)
            z.ell(x - 2.2, y - 2.2, 1.8, 1.8, (230, 190, 245, 255), outline=None)
    for sx in (-1, 1):
        z.ell(50 + sx * 6, 46, 1.8, 2.4, WEISS, outline=None)
    z.d.arc([z.P(45, 49), z.P(55, 55)], 20, 160, fill=WEISS, width=z.lw)


def _pflaume(z, f, t):
    lila, dunkel = (106, 27, 154, 255), (70, 15, 100, 255)
    z.linie([(50, 26), (52, 12)], (110, 80, 50, 255), 2.5)
    z.ell(62, 16, 12, 6, (67, 160, 71, 255), outline=(46, 125, 50, 255), winkel=-25)
    z.ell(50, 56, 28, 30, lila, outline=dunkel)
    z.d.arc([z.P(46, 28), z.P(58, 86)], 100, 260, fill=dunkel, width=z.lw)
    z.ell(38, 44, 5, 8, (200, 150, 230, 180), outline=None, winkel=20)
    for sx in (-1, 1):
        z.ell(50 + sx * 8, 56, 2, 2.6, WEISS, outline=None)
    z.d.arc([z.P(43, 59), z.P(57, 67)], 20, 160, fill=WEISS, width=z.lw)


ZEICHNER.update({"regenbogen": _regenbogen, "blatt": _blatt, "frosch": _frosch, "traube": _traube,
                 "pflaume": _pflaume})
ANIMIERT.update({"regenbogen", "blatt", "frosch"})
HINTERGRUND.update({"regenbogen": (225, 242, 255, 255)})


def _gesicht(z, cx, cy, gr=1.0, farbe=LINIE):
    for sx in (-1, 1):
        z.ell(cx + sx * 7 * gr, cy, 3.2 * gr, 3.8 * gr, WEISS, outline=None)
        z.ell(cx + sx * 7 * gr, cy + 0.6 * gr, 2 * gr, 2.4 * gr, farbe, outline=None)
        z.ell(cx + sx * 12 * gr, cy + 6 * gr, 3 * gr, 1.8 * gr, (255, 140, 160, 150), outline=None)
    z.d.arc([z.P(cx - 5 * gr, cy + 3 * gr), z.P(cx + 5 * gr, cy + 9 * gr)], 20, 160, fill=farbe, width=z.lw + 1)


def _form_farbe(f, standard):
    return f if f else standard


def _kreis(z, f, t):
    farbe = _form_farbe(f, (229, 57, 53, 255))
    s = 1 + 0.04 * math.sin(t * 4)
    z.ell(50, 52, 32 * s, 32 * s, farbe, outline=mischen(farbe, (0, 0, 0, 255), 0.3))
    _gesicht(z, 50, 48, 1.6)


def _dreieck(z, f, t):
    farbe = _form_farbe(f, (67, 160, 71, 255))
    w = math.sin(t * 3) * 4
    c, s_ = math.cos(math.radians(w)), math.sin(math.radians(w))
    ecken = [(50, 18), (82, 78), (18, 78)]
    pts = [(50 + (x - 50) * c - (y - 55) * s_, 55 + (x - 50) * s_ + (y - 55) * c) for x, y in ecken]
    z.poly(pts, farbe, outline=mischen(farbe, (0, 0, 0, 255), 0.3))
    for k, (x, y) in enumerate(pts):  # Ecken leuchten nacheinander auf
        if int(t * 2) % 3 == k:
            z.stern(x, y, 7, (255, 214, 64, 255))
    _gesicht(z, 50, 58, 1.4)


def _viereck(z, f, t):
    farbe = _form_farbe(f, (30, 136, 229, 255))
    w = math.sin(t * 3) * 4
    c, s_ = math.cos(math.radians(w)), math.sin(math.radians(w))
    ecken = [(20, 22), (80, 22), (80, 82), (20, 82)]
    pts = [(50 + (x - 50) * c - (y - 52) * s_, 52 + (x - 50) * s_ + (y - 52) * c) for x, y in ecken]
    z.poly(pts, farbe, outline=mischen(farbe, (0, 0, 0, 255), 0.3))
    for k, (x, y) in enumerate(pts):
        if int(t * 2) % 4 == k:
            z.stern(x, y, 7, (255, 214, 64, 255))
    _gesicht(z, 50, 48, 1.6)


def _formen(z, f, t):
    for k, (fn, x, y, gr) in enumerate([("k", 28, 40, 1), ("d", 70, 36, 1), ("v", 48, 72, 1)]):
        hops = abs(math.sin(t * 4 + k * 1.2)) * 4
        if fn == "k":
            z.ell(x, y - hops, 16, 16, (229, 57, 53, 255), outline=(150, 30, 30, 255))
        elif fn == "d":
            z.poly([(x, y - 18 - hops), (x + 17, y + 13 - hops), (x - 17, y + 13 - hops)], (67, 160, 71, 255),
                   outline=(40, 100, 40, 255))
        else:
            z.poly([(x - 15, y - 15 - hops), (x + 15, y - 15 - hops), (x + 15, y + 15 - hops),
                    (x - 15, y + 15 - hops)], (30, 136, 229, 255), outline=(20, 80, 150, 255))
        _gesicht(z, x, y - hops + (4 if fn == "d" else 0), 0.55)


def _ball(z, f, t):
    hops = abs(math.sin(t * 4)) * 14
    z.ell(50, 88, 22 - hops * 0.5, 4, (0, 0, 0, 50), outline=None)
    cy = 62 - hops
    farben = [(229, 57, 53, 255), (253, 216, 53, 255), (30, 136, 229, 255), WEISS, (67, 160, 71, 255), WEISS]
    for k, farbe in enumerate(farben):
        a0 = k * 60 + t * 90
        pts = [(50, cy)] + [(50 + 24 * math.cos(math.radians(a)), cy + 24 * math.sin(math.radians(a)))
                            for a in range(int(a0), int(a0) + 61, 6)]
        z.poly(pts, farbe, outline=None)
    z.ell(50, cy, 24, 24, None)
    z.ell(42, cy - 9, 5, 3, (255, 255, 255, 180), outline=None, winkel=-30)


def _partyhut(z, f, t):
    z.poly([(50, 12), (76, 84), (24, 84)], (171, 71, 188, 255))
    for k, y in enumerate((34, 52, 70)):
        b = (y - 12) / 72 * 26
        z.poly([(50 - b, y), (50 + b, y), (50 + b + 2, y + 6), (50 - b - 2, y + 6)],
               (253, 216, 53, 255) if k % 2 == 0 else (77, 208, 225, 255), outline=None)
    z.poly([(50, 12), (76, 84), (24, 84)], None)
    for k in range(5):
        a = t * 4 + k * 1.3
        z.ell(50 + math.cos(a) * 6, 10 + math.sin(a) * 3, 3, 3, [(229, 57, 53, 255), (253, 216, 53, 255),
              (30, 136, 229, 255), (67, 160, 71, 255), (255, 112, 67, 255)][k], outline=None)
    z.rrect(20, 82, 80, 88, 3, (255, 214, 64, 255))


def _pizza(z, f, t):
    z.poly([(50, 88), (14, 20), (86, 20)], (255, 213, 128, 255), outline=(200, 140, 60, 255))
    z.poly([(50, 80), (20, 26), (80, 26)], (229, 75, 50, 255), outline=None)
    z.rrect(12, 14, 88, 24, 5, (214, 150, 70, 255), outline=(170, 110, 50, 255))
    for x, y in ((38, 36), (60, 34), (50, 52), (44, 64), (58, 50)):
        z.ell(x, y, 5, 5, (180, 30, 40, 255), outline=(130, 20, 30, 255))
    for x, y in ((30, 30), (68, 40), (52, 70)):
        z.ell(x, y, 2.5, 4, (255, 245, 200, 255), outline=None)


def _fenster(z, f, t):
    z.rrect(16, 14, 84, 84, 3, (161, 110, 70, 255))
    z.rrect(22, 20, 78, 78, 1, (144, 202, 249, 255), outline=(120, 80, 50, 255))
    z.ell(62, 34, 7, 7, (255, 214, 64, 255), outline=None)
    for cx in (34, 50):
        x = cx + math.sin(t * 0.8) * 3
        z.ell(x, 58, 9, 5, WEISS, outline=None)
    z.rrect(48, 20, 52, 78, 0, (161, 110, 70, 255), outline=None)
    z.rrect(22, 47, 78, 51, 0, (161, 110, 70, 255), outline=None)
    w = math.sin(t * 1.5) * 2
    z.poly([(16, 12), (32 + w, 12), (24 + w, 86), (14, 86)], (239, 83, 80, 255))
    z.poly([(84, 12), (68 - w, 12), (76 - w, 86), (86, 86)], (239, 83, 80, 255))
    z.rrect(10, 84, 90, 90, 2, (161, 110, 70, 255))


def _geschenk(z, f, t):
    w = math.sin(t * 5) * 2
    z.rrect(18, 40, 82, 88, 3, (30, 136, 229, 255))
    z.rrect(14, 30 + w * 0.3, 86, 42 + w * 0.3, 3, (66, 165, 245, 255))
    z.rrect(45, 30, 55, 88, 0, (229, 57, 53, 255), outline=None)
    z.rrect(18, 58, 82, 66, 0, (229, 57, 53, 255), outline=None)
    for sx in (-1, 1):
        z.ell(50 + sx * 10, 24 + w * 0.3, 10, 6, (229, 57, 53, 255), winkel=sx * 25)
    z.ell(50, 27 + w * 0.3, 4, 4, (198, 40, 40, 255))
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(20 + k * 30, 14 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _stern_form(z, f, t):
    """Lachender fünfzackiger Stern (Form)."""
    farbe = _form_farbe(f, (253, 216, 53, 255))
    s = 1 + 0.04 * math.sin(t * 4)
    pts = []
    for i in range(10):
        r = (40 if i % 2 == 0 else 18) * s
        a = math.radians(-90 + i * 36)
        pts.append((50 + r * math.cos(a), 54 + r * math.sin(a)))
    z.poly(pts, farbe, outline=mischen(farbe, (0, 0, 0, 255), 0.3))
    _gesicht(z, 50, 52, 1.2)


ZEICHNER.update({"kreis": _kreis, "dreieck": _dreieck, "viereck": _viereck, "formen": _formen, "ball": _ball,
                 "partyhut": _partyhut, "pizza": _pizza, "fenster": _fenster, "geschenk": _geschenk})
ANIMIERT.update({"kreis", "dreieck", "viereck", "formen", "ball", "partyhut", "fenster", "geschenk"})
ZEICHNER["stern"] = _stern_form
ANIMIERT.add("stern")
FORMFARBE = {"kreis", "dreieck", "viereck", "stern"}


# --- Gute-Nacht-Bilder ----------------------------------------------------

def _schaf_zeichnen(z, cx, cy, s=1.0, t=0.0, augen_zu=True):
    """Kuscheliges Schäfchen (Wolle aus Kreisen, dunkler Kopf)."""
    wolle = (250, 248, 240, 255)
    rand = (170, 160, 150, 255)
    for dx in (-14, 14):
        z.rrect(cx + dx * s - 3 * s, cy + 10 * s, cx + dx * s + 3 * s, cy + 24 * s, 2 * s, (90, 75, 80, 255))
    z.ell(cx, cy + 2 * s, 24 * s, 16 * s, wolle, outline=rand)
    for k in range(10):
        a = math.radians(k * 36)
        z.ell(cx + math.cos(a) * 21 * s, cy + 2 * s + math.sin(a) * 13 * s, 7 * s, 7 * s, wolle, outline=rand)
    z.ell(cx, cy + 2 * s, 20 * s, 12 * s, wolle, outline=None)
    kx, ky = cx - 20 * s, cy - 6 * s
    z.ell(kx - 8 * s, ky - 2 * s, 6 * s, 3 * s, (110, 90, 95, 255), winkel=-25)
    z.ell(kx + 8 * s, ky - 2 * s, 6 * s, 3 * s, (110, 90, 95, 255), winkel=25)
    z.ell(kx, ky + 3 * s, 9 * s, 11 * s, (110, 90, 95, 255))
    for k in range(4):
        z.ell(kx - 6 * s + k * 4 * s, ky - 7 * s, 4 * s, 4 * s, wolle, outline=rand)
    if augen_zu:
        z.d.arc([z.P(kx - 6 * s, ky), z.P(kx - 1 * s, ky + 4 * s)], 20, 160, fill=WEISS, width=z.lw)
        z.d.arc([z.P(kx + 1 * s, ky), z.P(kx + 6 * s, ky + 4 * s)], 20, 160, fill=WEISS, width=z.lw)
    else:
        for ax in (-3.5, 3.5):
            z.ell(kx + ax * s, ky + 2 * s, 2 * s, 2.4 * s, WEISS, outline=None)
            z.ell(kx + ax * s, ky + 2.5 * s, 1.1 * s, 1.4 * s, LINIE, outline=None)
    z.ell(kx - 5.5 * s, ky + 8 * s, 2.2 * s, 1.4 * s, (255, 150, 170, 255), outline=None)
    z.ell(kx + 5.5 * s, ky + 8 * s, 2.2 * s, 1.4 * s, (255, 150, 170, 255), outline=None)


def _kuscheltier(z, f, t):
    """Kuscheltier: ein Schäfchen mit Schleife, das sanft atmet."""
    atem = 1 + 0.03 * math.sin(t * 2)
    z.ell(50, 86, 30, 4, (0, 0, 0, 40), outline=None)
    _schaf_zeichnen(z, 56, 56, 1.25 * atem, t)
    z.ell(36, 66, 5, 3.5, (229, 57, 53, 255), winkel=30)
    z.ell(26, 66, 5, 3.5, (229, 57, 53, 255), winkel=-30)
    z.ell(31, 66, 2.2, 2.2, (198, 40, 40, 255))
    for k in range(2):
        a = (t * 0.6 + k / 2) % 1
        z.stern(76 + 6 * k, 22 - 10 * a, 4 * (1 - a * 0.5), (255, 214, 64, int(255 * (1 - a))))


def _schaf(z, f, t):
    """Schäfchen mit offenen Augen (zum Schäfchen-Zählen), hüpft leicht."""
    hops = abs(math.sin(t * 3)) * 5
    z.ell(50, 88, 26, 4, (0, 0, 0, 40), outline=None)
    _schaf_zeichnen(z, 56, 54 - hops, 1.3, t, augen_zu=False)


def _lampe(z, f, t):
    """Kleines Nachtlicht in Mondform, das warm leuchtet."""
    glanz = 0.8 + 0.2 * math.sin(t * 1.5)
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(6, 0, -1):
        r = 14 + k * 5
        d.ellipse([z.P(50 - r, 42 - r), z.P(50 + r, 42 + r)], fill=(255, 220, 120, int(28 * glanz)))
    z.img.alpha_composite(lay)
    z.rrect(30, 74, 70, 84, 4, (121, 134, 203, 255))
    z.rrect(44, 62, 56, 76, 2, (159, 168, 218, 255))
    z.ell(50, 42, 22, 22, (255, 236, 150, 255), outline=(240, 190, 70, 255))
    z.ell(42, 32, 6, 4, (255, 252, 230, 220), outline=None, winkel=-35)
    z.d.arc([z.P(40, 40), z.P(46, 45)], 20, 160, fill=LINIE, width=z.lw)
    z.d.arc([z.P(50, 40), z.P(56, 45)], 20, 160, fill=LINIE, width=z.lw)
    z.d.arc([z.P(44, 47), z.P(52, 52)], 20, 160, fill=LINIE, width=z.lw)
    z.ell(41, 50, 2.5, 1.6, (255, 150, 170, 255), outline=None)
    z.ell(56, 50, 2.5, 1.6, (255, 150, 170, 255), outline=None)


def _buch(z, f, t):
    """Aufgeschlagenes Bilderbuch mit Mond und Stern."""
    blatt = math.sin(t * 1.2) * 3
    z.ell(50, 84, 36, 4, (0, 0, 0, 40), outline=None)
    z.poly([(12, 30), (50, 36), (88, 30), (88, 78), (50, 84), (12, 78)], (30, 136, 229, 255))
    z.poly([(15, 28), (50, 34), (50, 80), (15, 74)], (255, 252, 240, 255))
    z.poly([(50, 34), (85, 28 + blatt), (85, 74 + blatt), (50, 80)], (255, 252, 240, 255))
    z.linie([(50, 34), (50, 80)], LINIE, 1.2)
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([z.P(22, 40), z.P(42, 60)], fill=(255, 214, 64, 255))
    d.ellipse([z.P(28, 36), z.P(46, 56)], fill=(0, 0, 0, 0))
    z.img.alpha_composite(lay)
    z.stern(38, 66, 4, (255, 214, 64, 255))
    for k in range(4):
        y = 44 + k * 7 + blatt * (k / 4)
        z.linie([(57, y), (78, y - 1)], (160, 160, 180, 255), 1.6)
    for k in range(3):
        a = t * 2.5 + k * 2.1
        z.stern(26 + k * 24, 16 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


ZEICHNER.update({"kuscheltier": _kuscheltier, "schaf": _schaf, "lampe": _lampe, "buch": _buch})
ANIMIERT.update({"kuscheltier", "schaf", "lampe", "buch"})
HINTERGRUND.update({"lampe": (40, 53, 107, 255), "kuscheltier": (225, 230, 255, 255)})


# --- Nikolaus-Bilder --------------------------------------------------------

def _nikolaus(z, f, t):
    """Freundlicher Nikolaus: rote Bischofsmütze mit Stern, weißer Bart, lachendes Gesicht."""
    wackel = math.sin(t * 2.5) * 2
    rot, gold = (211, 47, 47, 255), (255, 202, 40, 255)
    # Mütze (Mitra)
    # spitze Bischofsmütze aus zwei Bögen, die sich oben treffen
    spitze = (50 + wackel * 0.3, 5)
    links = [(31 + 19 * (1 - math.cos(math.pi / 2 * k / 10)), 44 - 39 * math.sin(math.pi / 2 * k / 10))
             for k in range(10)]
    rechts = [(100 - x, y) for x, y in reversed(links)]
    z.poly(links + [spitze] + rechts, rot)
    z.poly([(47.5, 44), (47.5, 9), (52.5, 9), (52.5, 44)], gold, outline=None)
    z.poly(links + [spitze] + rechts, None)
    z.rrect(30, 38, 70, 46, 2, gold)
    z.stern(50, 26, 6.5, WEISS)
    # Gesicht
    z.ell(50, 54, 18, 15, HAUT, outline=HAUT_LINIE)
    # Bart (Wolken)
    for x, y, r in ((34, 64, 8), (42, 72, 9), (50, 76, 10), (58, 72, 9), (66, 64, 8), (50, 66, 9)):
        z.ell(x, y, r, r, WEISS, outline=(190, 190, 200, 255))
    z.ell(50, 66, 14, 7, WEISS, outline=None)
    # Schnurrbart + Mund
    z.ell(44, 61, 6, 3, WEISS, outline=(190, 190, 200, 255), winkel=-15)
    z.ell(56, 61, 6, 3, WEISS, outline=(190, 190, 200, 255), winkel=15)
    z.ell(50, 65.5, 3.2, 2.2, (198, 40, 40, 255), outline=None)
    # Augen (fröhlich zugekniffen) und Bäckchen
    for sx in (-1, 1):
        z.d.arc([z.P(50 + sx * 7 - 3, 50), z.P(50 + sx * 7 + 3, 55)], 200, 340, fill=LINIE, width=z.lw)
        z.ell(50 + sx * 12, 57, 3.2, 2, (244, 143, 177, 255), outline=None)
    z.ell(50, 57, 2.6, 2.2, (239, 154, 154, 255), outline=None)
    for k, (x, y) in enumerate(((18, 26), (82, 30))):
        a = t * 3 + k * 2.1
        z.stern(x, y + 3 * math.sin(a), 4 * (0.6 + 0.4 * math.sin(a * 2)), gold)


def _teller(z, f, t):
    """Nikolausteller mit Mandarine, Apfel, Nüssen und Schokoladenstern."""
    z.ell(50, 66, 40, 16, (144, 202, 249, 255), outline=(30, 136, 229, 255))
    z.ell(50, 64, 31, 11, WEISS, outline=None)
    # Nüsse
    for x, y in ((28, 62), (34, 68), (70, 66)):
        z.ell(x, y, 5, 4, (161, 110, 70, 255))
        z.linie([(x - 3, y), (x + 3, y)], (120, 80, 50, 255), 0.8)
    # Apfel
    z.ell(62, 52, 12, 11, (229, 57, 53, 255))
    z.linie([(62, 42), (63, 36)], (121, 85, 72, 255), 1.4)
    z.ell(67, 38, 4, 2, (76, 175, 80, 255), winkel=-30)
    z.ell(58, 48, 3, 2, (255, 255, 255, 140), outline=None)
    # Mandarine
    z.ell(42, 52, 12, 11, (255, 152, 0, 255))
    for k in range(5):
        a = math.radians(k * 72)
        z.ell(42 + math.cos(a) * 6, 52 + math.sin(a) * 5, 0.9, 0.9, (230, 120, 0, 255), outline=None)
    z.ell(42, 41.5, 2.5, 1.6, (76, 175, 80, 255), outline=None)
    # Schokoladenstern
    z.stern(52, 69, 7, (121, 85, 72, 255))
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(22 + k * 28, 18 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _herz(z, f, t):
    """Lachendes Herz, das sanft pocht."""
    s = 1 + 0.06 * max(0.0, math.sin(t * 5))
    pts = []
    for k in range(60):
        a = 2 * math.pi * k / 60
        x = 16 * math.sin(a) ** 3
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((50 + x * 2.2 * s, 52 + y * 2.2 * s))
    z.poly(pts, (233, 30, 99, 255))
    z.ell(36, 38, 6, 4, (255, 255, 255, 120), outline=None, winkel=-35)
    for sx in (-1, 1):
        z.ell(50 + sx * 9, 48, 2.4, 3, LINIE, outline=None)
        z.ell(50 + sx * 15, 56, 3.5, 2, (248, 187, 208, 255), outline=None)
    z.d.arc([z.P(43, 50), z.P(57, 60)], 20, 160, fill=LINIE, width=z.lw + 1)
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(20 + k * 30, 14 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


ZEICHNER.update({"nikolaus": _nikolaus, "teller": _teller, "herz": _herz})
ANIMIERT.update({"nikolaus", "teller", "herz"})


def schatten(img, farbe=(70, 50, 110)):
    """Schattenbild (Silhouette) für Rätsel: gleiche Form, eine Farbe."""
    # halbtransparente Details (Bäckchen, Glanzlichter) nicht durchscheinen lassen: Alpha vollflächig
    a = img.getchannel("A").point(lambda v: 255 if v > 24 else v * 10)
    s = Image.new("RGBA", img.size, farbe + (255,))
    s.putalpha(a)
    return s


def bild_sprite(typ, groesse, farbe=None, t=0.0, silhouette=False):
    """Rundes Bild mit Rahmen. farbe = Rahmenfarbe (und Blumenfarbe).
    silhouette=True: Inhalt als einfarbiges Schattenbild (für Rate-Spiele)."""
    f = rgb(farbe) if farbe else None
    z = Zeichner(groesse)
    rahmen = f or (255, 183, 77, 255)
    hg = HINTERGRUND.get(typ, WEISS)
    if silhouette and sum(hg[:3]) < 3 * 110:  # dunkles Schattenbild auf dunklem Grund wäre unsichtbar
        hg = WEISS
    z.ell(50, 51.5, 47, 47, (0, 0, 0, 45), outline=None)
    z.ell(50, 50, 47, 47, hg, outline=rahmen, breite=int(2.6 * z.u))
    if typ == "sonne":
        s = sonne_sprite(int(z.S * 0.25)).rotate(-t * 20, resample=Image.BICUBIC)
        if silhouette:
            s = schatten(s)
        z.img.alpha_composite(s, ((z.S - s.width) // 2, (z.S - s.height) // 2))
    elif typ.startswith("figur:"):  # eine der Liederwiese-Figuren im Kreis (z. B. als Auflösung)
        import grafik as G
        fg = int(z.S * 0.74)
        fs = G.Figur(typ.split(":", 1)[1]).sprite(fg, mund=0.6, arm=0.5 + 0.3 * math.sin(t * 4))
        fs = fs.resize((fg, fg), Image.LANCZOS)
        if silhouette:
            fs = schatten(fs)
        z.img.alpha_composite(fs, ((z.S - fg) // 2, int(z.S * 0.15)))
    elif typ in ZEICHNER:
        # Inhalt auf eigene Ebene zeichnen und auf den Kreis beschneiden
        inhalt = Zeichner(groesse)
        ZEICHNER[typ](inhalt, f if typ in ("blume", "fisch") or typ in FORMFARBE or typ in FARBIG else None, t)
        maske = Image.new("L", z.img.size, 0)
        ImageDraw.Draw(maske).ellipse([z.P(4.5, 4.5), z.P(95.5, 95.5)], fill=255)
        alpha = Image.composite(inhalt.img.getchannel("A"), Image.new("L", z.img.size, 0), maske)
        inhalt.img.putalpha(alpha)
        z.img.alpha_composite(schatten(inhalt.img) if silhouette else inhalt.img)
    return z.fertig()


# --- Winter-Bilder -----------------------------------------------------------

def _flocke_zeichnen(z, cx, cy, r, farbe=(144, 202, 249, 255), drehung=0.0, breite=None):
    """Sechsstrahlige Schneeflocke mit kleinen Seitenästen."""
    b = breite or max(1.0, r * 0.09)
    for k in range(6):
        a = math.radians(drehung + k * 60)
        ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
        z.linie([(cx, cy), (ex, ey)], farbe, b)
        for f in (0.45, 0.7):
            mx, my = cx + r * f * math.cos(a), cy + r * f * math.sin(a)
            for sa in (-40, 40):
                a2 = a + math.radians(sa)
                z.linie([(mx, my), (mx + r * 0.25 * math.cos(a2), my + r * 0.25 * math.sin(a2))], farbe, b * 0.85)
    z.ell(cx, cy, r * 0.14, r * 0.14, farbe, outline=None)


def _schneeflocke(z, f, t):
    """Große Schneeflocke, die sich langsam dreht und glitzert."""
    _flocke_zeichnen(z, 50, 50, 36, (66, 165, 245, 255), drehung=t * 15, breite=3.2)
    _flocke_zeichnen(z, 50, 50, 36, (227, 242, 253, 255), drehung=t * 15, breite=1.2)
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(20 + k * 30, 14 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _muetze_zeichnen(z, cx, cy, s, farbe=(229, 57, 53, 255)):
    hell = (255, 255, 255, 255)
    z.poly([(cx - 24 * s, cy + 6 * s), (cx - 20 * s, cy - 14 * s), (cx - 6 * s, cy - 26 * s),
            (cx + 6 * s, cy - 26 * s), (cx + 20 * s, cy - 14 * s), (cx + 24 * s, cy + 6 * s)], farbe)
    for k in range(3):
        y = cy - 18 * s + k * 7 * s
        z.linie([(cx - 18 * s + k * 1.5 * s, y), (cx + 18 * s - k * 1.5 * s, y)], (255, 255, 255, 170), 1.6 * s)
    z.rrect(cx - 26 * s, cy + 2 * s, cx + 26 * s, cy + 12 * s, 4 * s, hell)
    z.ell(cx, cy - 30 * s, 7 * s, 7 * s, hell)


def _schneemann(z, f, t):
    """Lachender Schneemann mit Möhrennase, Mütze und Schal."""
    wackel = math.sin(t * 2) * 1.5
    weiss, rand = (255, 255, 255, 255), (144, 164, 174, 255)
    z.ell(50, 96, 34, 6, (187, 222, 251, 255), outline=None)
    z.ell(50, 78, 22, 17, weiss, outline=rand)
    z.ell(50, 52, 16, 13, weiss, outline=rand)
    z.ell(50 + wackel * 0.2, 31, 12, 11, weiss, outline=rand)
    for y in (48, 56, 74, 82):
        z.ell(50, y, 2.2, 2.2, (55, 71, 79, 255), outline=None)
    # Arme (Zweige)
    braun = (121, 85, 72, 255)
    z.linie([(35, 50), (18, 40 + wackel)], braun, 1.6)
    z.linie([(22, 43 + wackel), (17, 36 + wackel)], braun, 1.2)
    z.linie([(65, 50), (82, 40 - wackel)], braun, 1.6)
    z.linie([(78, 43 - wackel), (84, 36 - wackel)], braun, 1.2)
    # Schal
    z.rrect(37, 40, 63, 45, 2, (30, 136, 229, 255))
    z.poly([(55, 43), (61, 43), (63, 56), (57, 56)], (30, 136, 229, 255))
    # Gesicht
    for sx in (-1, 1):
        z.ell(50 + sx * 4.5 + wackel * 0.2, 28, 1.8, 2.1, LINIE, outline=None)
        z.ell(50 + sx * 7.5 + wackel * 0.2, 33, 2.2, 1.4, (248, 187, 208, 255), outline=None)
    z.poly([(50 + wackel * 0.2, 31), (50 + wackel * 0.2, 34), (61 + wackel * 0.2, 33)], (255, 140, 30, 255))
    z.d.arc([z.P(45 + wackel * 0.2, 33), z.P(55 + wackel * 0.2, 38.5)], 20, 160, fill=LINIE, width=z.lw)
    _muetze_zeichnen(z, 50 + wackel * 0.2, 20, 0.45)
    # fallende Flöckchen
    for k in range(5):
        y = (t * 12 + k * 21) % 90 + 5
        _flocke_zeichnen(z, 12 + k * 19, y, 2.6, (144, 202, 249, 255), breite=0.7)


def _muetze(z, f, t):
    """Rote Bommelmütze."""
    w = math.sin(t * 3) * 2
    z.ell(50, 86, 30, 5, (0, 0, 0, 35), outline=None)
    _muetze_zeichnen(z, 50, 58 + w * 0.3, 1.25)


def _schal(z, f, t):
    """Gestreifter Schal mit Fransen, der im Wind weht."""
    w = math.sin(t * 2.5) * 3
    blau, weiss = (30, 136, 229, 255), (255, 255, 255, 255)
    z.poly([(16, 30), (84, 30), (84, 44), (16, 44)], blau)
    for x in range(24, 84, 12):
        z.poly([(x, 30), (x + 5, 30), (x + 5, 44), (x, 44)], weiss, outline=None)
    z.poly([(16, 30), (84, 30), (84, 44), (16, 44)], None)
    z.poly([(62, 40), (74, 40), (76 + w, 80), (64 + w, 80)], blau)
    for k, y in enumerate(range(48, 78, 8)):
        z.poly([(62.5 + (y - 40) * w / 40 * 0.5, y), (74.5 + (y - 40) * w / 40 * 0.5, y),
                (74.8 + (y - 40) * w / 40 * 0.5, y + 4), (62.8 + (y - 40) * w / 40 * 0.5, y + 4)], weiss, outline=None)
    z.poly([(62, 40), (74, 40), (76 + w, 80), (64 + w, 80)], None)
    for k in range(5):
        x = 64.5 + w + k * 2.6
        z.linie([(x, 80), (x + w * 0.2, 87)], blau, 1.2)


ZEICHNER.update({"schneeflocke": _schneeflocke, "schneemann": _schneemann, "muetze": _muetze, "schal": _schal})
ANIMIERT.update({"schneeflocke", "schneemann", "muetze", "schal"})
HINTERGRUND.update({"schneeflocke": (232, 245, 253, 255), "schneemann": (227, 242, 253, 255)})


# --- Backen und Winter-Spaß --------------------------------------------------

TEIG = (255, 224, 178, 255)
TEIG_RAND = (214, 160, 90, 255)


def _plaetzchen_zeichnen(z, form, cx, cy, r, farbe=TEIG, rand=TEIG_RAND, deko=True):
    if form == "stern":
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.45
            a = math.radians(-90 + i * 36)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        z.poly(pts, farbe, outline=rand)
    elif form == "herz":
        pts = []
        for k in range(40):
            a = 2 * math.pi * k / 40
            x = 16 * math.sin(a) ** 3
            y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
            pts.append((cx + x * r / 17, cy + y * r / 17))
        z.poly(pts, farbe, outline=rand)
    else:  # Mond
        lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.ellipse([z.P(cx - r, cy - r), z.P(cx + r, cy + r)], fill=farbe, outline=rand, width=z.lw)
        d.ellipse([z.P(cx - r * 0.3, cy - r * 1.05), z.P(cx + r * 1.4, cy + r * 0.75)], fill=(0, 0, 0, 0))
        z.img.alpha_composite(lay)
    if deko:
        for k, (dx, dy) in enumerate(((-0.25, -0.1), (0.2, 0.05), (0, 0.3))):
            z.ell(cx + dx * r, cy + dy * r, r * 0.07, r * 0.07, [(229, 57, 53, 255), (67, 160, 71, 255),
                                                                  (30, 136, 229, 255)][k], outline=None)


def _mehl(z, f, t):
    """Mehltüte mit Weizenähre, ein bisschen Mehl staubt."""
    z.ell(50, 88, 26, 4, (0, 0, 0, 35), outline=None)
    z.poly([(28, 30), (72, 30), (76, 86), (24, 86)], (245, 240, 225, 255))
    z.poly([(28, 30), (36, 20), (64, 20), (72, 30)], (230, 222, 200, 255))
    z.rrect(32, 46, 68, 70, 4, (66, 165, 245, 255))
    z.d.text(z.P(37, 50), "MEHL", font=schrift(z.S * 0.09), fill=(255, 255, 255, 255))
    z.linie([(50, 76), (50, 84)], (191, 144, 0, 255), 1.2)
    for k in range(3):
        z.ell(47, 78 + k * 2.2, 1.6, 1, (191, 144, 0, 255), outline=None, winkel=-30)
        z.ell(53, 78 + k * 2.2, 1.6, 1, (191, 144, 0, 255), outline=None, winkel=30)
    for k in range(6):
        a = (t * 0.7 + k / 6) % 1
        z.ell(40 + k * 4 + math.sin(k + t) * 3, 18 - a * 14, 1.6, 1.6, (255, 255, 255, int(230 * (1 - a))),
              outline=None)


def _ei_zeichnen(z, cx, cy, s=1.0):
    z.ell(cx, cy, 12 * s, 15 * s, (255, 248, 235, 255), outline=(200, 170, 130, 255))
    z.ell(cx - 4 * s, cy - 6 * s, 3 * s, 4 * s, (255, 255, 255, 200), outline=None)


def _ei(z, f, t):
    """Zwei Eier (bzw. ein Ei als Zählobjekt)."""
    w = math.sin(t * 3) * 1.5
    z.ell(50, 84, 30, 4, (0, 0, 0, 35), outline=None)
    _ei_zeichnen(z, 38, 62 + w, 1.4)
    _ei_zeichnen(z, 64, 64 - w, 1.4)


def _schuessel(z, f, t):
    """Rührschüssel mit Teig und kreisendem Kochlöffel."""
    z.ell(50, 86, 34, 5, (0, 0, 0, 35), outline=None)
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    z2 = ImageDraw.Draw(lay)
    z.ell(50, 52, 34, 9, TEIG, outline=TEIG_RAND)
    a = t * 4
    lx, ly = 50 + math.cos(a) * 12, 52 + math.sin(a) * 3
    z.linie([(lx, ly), (lx + 14, ly - 34)], (161, 110, 70, 255), 3.2)
    z.ell(lx, ly + 1, 5, 3, (161, 110, 70, 255))
    z.poly([(16, 52), (84, 52), (76, 80), (24, 80)], (100, 181, 246, 255))
    z.ell(50, 52, 34, 9, None)
    for x in (30, 50, 70):
        z.ell(x, 66, 3, 3, (255, 255, 255, 200), outline=None)
    del lay, z2


def _teig(z, f, t):
    """Ausgerollter Teig mit Nudelholz und ausgestochenen Plätzchen."""
    roll = math.sin(t * 2) * 6
    z.poly([(12, 50), (78, 38), (90, 74), (22, 86)], TEIG, outline=TEIG_RAND)
    _plaetzchen_zeichnen(z, "stern", 40, 66, 9, (255, 236, 200, 255), deko=False)
    _plaetzchen_zeichnen(z, "herz", 62, 62, 9, (255, 236, 200, 255), deko=False)
    x = 50 + roll
    z.rrect(x - 26, 28, x + 26, 40, 6, (190, 140, 90, 255))
    z.rrect(x - 34, 31, x - 25, 37, 3, (161, 110, 70, 255))
    z.rrect(x + 25, 31, x + 34, 37, 3, (161, 110, 70, 255))


def _ofen(z, f, t):
    """Backofen mit Plätzchen hinter der Scheibe, warmes Leuchten."""
    glanz = 0.75 + 0.25 * math.sin(t * 3)
    z.rrect(16, 18, 84, 88, 6, (236, 239, 241, 255), outline=(120, 144, 156, 255))
    for k in range(4):
        z.ell(28 + k * 14, 26, 3.5, 3.5, (120, 144, 156, 255))
    z.rrect(24, 36, 76, 78, 4, (int(255 * glanz), int(167 * glanz + 40), 38, 255), outline=(84, 110, 122, 255))
    for k, form in enumerate(("stern", "herz", "mond")):
        _plaetzchen_zeichnen(z, form, 34 + k * 16, 60, 6, deko=False)
    z.linie([(26, 70), (74, 70)], (84, 110, 122, 255), 1.2)
    z.rrect(30, 40, 70, 43, 1.5, (84, 110, 122, 255))
    for k in range(3):
        a = (t * 0.6 + k / 3) % 1
        x = 36 + k * 14
        z.linie([(x, 14 - a * 8), (x + 2 * math.sin(t * 3 + k), 8 - a * 8)], (255, 255, 255, int(200 * (1 - a))), 1.4)


def _plaetzchen(z, f, t):
    """Blech mit Plätzchen in Stern-, Herz- und Mondform, die glitzern."""
    z.rrect(10, 50, 90, 86, 4, (176, 190, 197, 255), outline=(120, 144, 156, 255))
    for k, (form, x, y) in enumerate((("stern", 28, 62), ("herz", 50, 66), ("mond", 72, 62),
                                       ("herz", 32, 78), ("stern", 68, 78))):
        _plaetzchen_zeichnen(z, form, x, y, 9)
    _plaetzchen_zeichnen(z, "stern", 50, 30, 17)
    for k in range(3):
        a = t * 3 + k * 2.1
        z.stern(20 + k * 30, 14 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _schlitten(z, f, t):
    """Roter Holzschlitten im Schnee."""
    w = math.sin(t * 2) * 2
    z.ell(50, 84, 38, 5, (227, 242, 253, 255), outline=None)
    rot = (211, 47, 47, 255)
    z.d.arc([z.P(12 + w, 58), z.P(28 + w, 82)], 90, 270, fill=(120, 80, 50, 255), width=int(z.lw * 1.6))
    z.linie([(20 + w, 82), (84 + w, 82)], (120, 80, 50, 255), 2.2)
    for x in (32, 68):
        z.linie([(x + w, 66), (x + w, 82)], (120, 80, 50, 255), 2)
    z.rrect(22 + w, 58, 82 + w, 68, 3, rot)
    for x in range(30, 80, 12):
        z.linie([(x + w, 59), (x + w, 67)], (183, 28, 28, 255), 1)
    z.linie([(20 + w, 70), (8, 54)], (255, 213, 79, 255), 1.4)
    for k in range(4):
        _flocke_zeichnen(z, 18 + k * 22, 20 + (k % 2) * 12, 4, (144, 202, 249, 255), drehung=t * 20, breite=1)


ZEICHNER.update({"mehl": _mehl, "ei": _ei, "schuessel": _schuessel, "teig": _teig, "ofen": _ofen,
                 "plaetzchen": _plaetzchen, "schlitten": _schlitten})
ANIMIERT.update({"mehl", "ei", "schuessel", "teig", "ofen", "plaetzchen", "schlitten"})
HINTERGRUND.update({"schlitten": (232, 245, 253, 255)})


# --- Advent ----------------------------------------------------------------

def _glocke(z, f, t):
    """Goldene Glocke mit roter Schleife, die hin und her schwingt."""
    w = math.sin(t * 5) * 14
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):  # um den Aufhängepunkt (50, 22) drehen
        x, y = x - 50, y - 22
        return (50 + x * c - y * si, 22 + x * si + y * c)
    gold, rand = (255, 202, 40, 255), (191, 144, 0, 255)
    pts = [R(50 + 6 * math.cos(math.pi * k / 10), 30 - 6 * math.sin(math.pi * k / 10)) for k in range(11)]
    pts = [R(30, 66), R(34, 46), R(40, 34)] + pts[::-1][1:-1] + [R(60, 34), R(66, 46), R(70, 66)]
    z.poly([R(28, 66), R(72, 66), R(74, 72), R(26, 72)], gold, outline=rand)
    z.poly(pts + [R(70, 66), R(30, 66)], gold, outline=rand)
    z.ell(*R(50, 76), 6, 6, (230, 180, 30, 255), outline=rand)
    z.ell(*R(40, 44), 3, 8, (255, 241, 170, 255), outline=None, winkel=w + 15)
    for sx in (-1, 1):
        z.ell(50 + sx * 9, 18, 9, 5, (211, 47, 47, 255), winkel=sx * 25)
    z.ell(50, 19, 3.5, 3.5, (183, 28, 28, 255))
    for k in range(3):
        a = t * 4 + k * 2.1
        z.stern(18 + k * 32, 86 + 3 * math.sin(a), 3.5 * (0.6 + 0.4 * math.sin(a * 2)), (255, 214, 64, 255))


def _kerze(z, f, t):
    """Rote Kerze mit flackernder Flamme und Tannenzweig."""
    flacker = 1 + 0.08 * math.sin(t * 17) + 0.05 * math.sin(t * 29)
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for k in range(5, 0, -1):
        r = 8 + k * 4
        d.ellipse([z.P(50 - r, 26 - r), z.P(50 + r, 26 + r)], fill=(255, 220, 120, 22))
    z.img.alpha_composite(lay)
    z.ell(30, 84, 16, 5, (56, 142, 60, 255), winkel=-10)
    z.ell(70, 84, 16, 5, (56, 142, 60, 255), winkel=10)
    z.rrect(40, 40, 60, 86, 3, (211, 47, 47, 255))
    z.ell(44, 48, 1.5, 6, (255, 255, 255, 120), outline=None)
    z.linie([(50, 40), (50, 34)], LINIE, 1)
    z.ell(50, 26, 5 * flacker, 9 * flacker, (255, 167, 38, 255), outline=None)
    z.ell(50, 28, 2.6, 5, (255, 241, 118, 255), outline=None)
    z.ell(42, 86, 3, 3, (229, 57, 53, 255))
    z.ell(58, 87, 3, 3, (255, 202, 40, 255))


def _tuer(z, f, t):
    """Haustür mit Adventskranz, die sich einen Spalt öffnet."""
    auf = (math.sin(t * 1.2) + 1) / 2 * 10
    z.rrect(22, 14, 78, 90, 3, (255, 236, 179, 255), outline=(161, 110, 70, 255))
    z.poly([(26, 18), (74 - auf, 18 + auf * 0.2), (74 - auf, 86 - auf * 0.2), (26, 86)], (141, 85, 60, 255),
           outline=(93, 64, 55, 255))
    z.ell(64 - auf, 54, 2.5, 2.5, (255, 202, 40, 255))
    lay = Image.new("RGBA", z.img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([z.P(36, 28), z.P(60, 52)], outline=(46, 125, 50, 255), width=int(z.u * 5))
    z.img.alpha_composite(lay)
    for x, y in ((40, 31), (56, 31), (36, 42), (60, 42), (48, 51)):
        z.ell(x, y, 2.2, 2.2, (229, 57, 53, 255), outline=None)
    z.ell(48, 27, 4, 2.5, (229, 57, 53, 255))


ZEICHNER.update({"glocke": _glocke, "kerze": _kerze, "tuer": _tuer})
ANIMIERT.update({"glocke", "kerze", "tuer"})


def _ente(z, f, t):
    """Gelbe Quietscheente, die auf dem Wasser schaukelt."""
    w = math.sin(t * 3) * 4
    gelb, rand = (255, 214, 0, 255), (230, 160, 0, 255)
    for k in range(3):
        x = 14 + k * 28 + math.sin(t * 2 + k) * 2
        z.ell(x, 84, 13, 3, (129, 212, 250, 255), outline=None)
    z.ell(52, 66 + w * 0.2, 28, 15, gelb, outline=rand, winkel=w * 0.5)
    z.poly([(74, 58 + w * 0.2), (86, 48 + w * 0.2), (82, 62 + w * 0.2)], gelb, outline=rand)
    z.ell(38, 40 + w * 0.3, 15, 14, gelb, outline=rand)
    z.ell(50, 63 + w * 0.2, 12, 6, (255, 235, 59, 255), outline=rand, winkel=-15 + w * 0.5)
    z.poly([(26, 39 + w * 0.3), (13, 43 + w * 0.3), (26, 47 + w * 0.3)], (255, 112, 67, 255),
           outline=(216, 67, 21, 255))
    z.ell(34, 36 + w * 0.3, 2.6, 3, LINIE, outline=None)
    z.ell(33.2, 35 + w * 0.3, 0.9, 0.9, WEISS, outline=None)
    z.ell(42, 44 + w * 0.3, 3, 1.8, (255, 160, 120, 255), outline=None)
    for k in range(2):
        a = (t * 0.8 + k / 2) % 1
        z.ell(66 + k * 8, 30 - a * 18, 3 - a, 3 - a, (179, 229, 252, int(220 * (1 - a))),
              outline=(129, 212, 250, int(255 * (1 - a))))


ZEICHNER["ente"] = _ente
ANIMIERT.add("ente")
HINTERGRUND["ente"] = (225, 245, 254, 255)


def _tannenbaum(z, f, t):
    """Geschmückter Tannenbaum mit Stern, Kugeln und funkelnden Lichtern."""
    gruen, rand = (46, 125, 50, 255), (27, 94, 32, 255)
    z.ell(50, 90, 26, 4, (0, 0, 0, 35), outline=None)
    z.rrect(45, 78, 55, 90, 2, (121, 85, 72, 255))
    for y0, b in ((24, 14), (40, 22), (58, 30)):
        z.poly([(50, y0 - 12), (50 + b, y0 + 20), (50 - b, y0 + 20)], gruen, outline=rand)
    farben = [(229, 57, 53, 255), (255, 202, 40, 255), (30, 136, 229, 255), (236, 64, 122, 255)]
    for k, (x, y) in enumerate(((44, 36), (57, 40), (40, 54), (60, 58), (50, 48), (34, 72), (66, 72), (50, 68))):
        z.ell(x, y, 3, 3, farben[k % 4])
    for k, (x, y) in enumerate(((52, 30), (46, 46), (56, 52), (42, 64), (58, 66), (48, 74))):
        h = 0.5 + 0.5 * math.sin(t * 4 + k * 1.7)
        z.ell(x, y, 1.6 + h, 1.6 + h, (255, 241, 118, int(150 + 105 * h)), outline=None)
    z.stern(50, 10, 8 * (1 + 0.06 * math.sin(t * 3)), (255, 214, 64, 255))


ZEICHNER["tannenbaum"] = _tannenbaum
ANIMIERT.add("tannenbaum")


# --- Bauernhof-Tiere --------------------------------------------------------

def _kuh(z, f, t):
    """Freundliche Kuh mit Flecken, Glocke und wedelndem Schwanz."""
    w = math.sin(t * 3) * 6
    weiss, rand, fleck = (255, 255, 255, 255), (93, 64, 55, 255), (66, 50, 45, 255)
    z.ell(50, 90, 30, 4, (0, 0, 0, 35), outline=None)
    for x in (34, 44, 60, 70):
        z.rrect(x - 3.5, 66, x + 3.5, 88, 2, weiss, outline=rand)
        z.rrect(x - 3.5, 84, x + 3.5, 89, 1.5, fleck, outline=None)
    z.linie([(80, 58), (88, 66 + w), (87, 76 + w)], rand, 1.4)
    z.ell(87, 78 + w, 2.5, 3.5, fleck, outline=None)
    z.ell(56, 60, 26, 15, weiss, outline=rand)
    z.ell(64, 54, 8, 6, fleck, outline=None, winkel=20)
    z.ell(48, 66, 6, 4, fleck, outline=None)
    z.ell(72, 64, 4, 5, fleck, outline=None)
    # Kopf
    z.ell(26, 40, 5, 3, (255, 236, 179, 255), outline=rand, winkel=-30)
    z.ell(46, 40, 5, 3, (255, 236, 179, 255), outline=rand, winkel=30)
    z.ell(20, 46, 6, 3.5, weiss, outline=rand, winkel=20)
    z.ell(52, 46, 6, 3.5, weiss, outline=rand, winkel=-20)
    z.ell(36, 50, 14, 13, weiss, outline=rand)
    z.ell(30, 44, 4, 5, fleck, outline=None)
    z.ell(36, 60, 11, 7, (248, 187, 208, 255), outline=rand)
    z.ell(32, 60, 1.5, 2, rand, outline=None)
    z.ell(40, 60, 1.5, 2, rand, outline=None)
    for sx in (-1, 1):
        z.ell(36 + sx * 5, 48, 2.2, 2.6, LINIE, outline=None)
        z.ell(36 + sx * 5 - 0.7, 47, 0.8, 0.8, WEISS, outline=None)
    z.d.arc([z.P(32, 61), z.P(40, 66)], 20, 160, fill=LINIE, width=z.lw)
    z.ell(36, 72, 3.5, 3.5, (255, 202, 40, 255), outline=(191, 144, 0, 255))


def _hund(z, f, t):
    """Fröhlicher Hund mit Schlappohren und wedelndem Schwanz."""
    w = math.sin(t * 8) * 10
    braun, hell, rand = (188, 143, 96, 255), (240, 220, 190, 255), (109, 76, 65, 255)
    z.ell(50, 90, 28, 4, (0, 0, 0, 35), outline=None)
    z.linie([(74, 62), (84, 50 - w * 0.3)], braun, 3)
    for x in (40, 50, 62, 70):
        z.rrect(x - 3.5, 70, x + 3.5, 88, 2, braun, outline=rand)
    z.ell(56, 66, 20, 12, braun, outline=rand)
    z.ell(54, 70, 10, 6, hell, outline=None)
    z.ell(34, 46, 15, 14, braun, outline=rand)
    z.ell(20, 50, 5, 11, (141, 110, 99, 255), outline=rand, winkel=15)
    z.ell(48, 50, 5, 11, (141, 110, 99, 255), outline=rand, winkel=-15)
    z.ell(34, 54, 8, 6, hell, outline=None)
    z.ell(34, 50, 3, 2.2, LINIE, outline=None)
    for sx in (-1, 1):
        z.ell(34 + sx * 5.5, 42, 2.2, 2.6, LINIE, outline=None)
        z.ell(34 + sx * 5.5 - 0.7, 41, 0.8, 0.8, WEISS, outline=None)
    z.d.arc([z.P(30, 53), z.P(38, 58)], 20, 160, fill=LINIE, width=z.lw)
    z.ell(36, 59, 2.5, 3, (239, 83, 80, 255), outline=None)


def _katze_bild(z, f, t):
    """Mimi Katze (die Figur) als Bild für Lieder."""
    from grafik import Figur
    g = int(z.S * 0.86)
    spr = Figur("katze").sprite(g // 2, mund=0.3 + 0.3 * abs(math.sin(t * 3)), arm=0.4 * math.sin(t * 2))
    spr = spr.resize((g, g), Image.LANCZOS)
    z.img.alpha_composite(spr, ((z.S - g) // 2, int(z.S * 0.08)))


ZEICHNER.update({"kuh": _kuh, "hund": _hund, "katze": _katze_bild})
ANIMIERT.update({"kuh", "hund", "katze"})
HINTERGRUND.update({"kuh": (232, 245, 233, 255), "hund": (255, 248, 225, 255)})


def _stiefel(z, f, t):
    """Zwei rote Winterstiefel mit Fellrand, die abwechselnd stampfen."""
    rot, rand, fell = (229, 57, 53, 255), (183, 28, 28, 255), (255, 248, 225, 255)
    for k, x in enumerate((26, 54)):
        hub = max(0.0, math.sin(t * 6 + k * math.pi)) * 8
        y = -hub
        z.ell(x + 6, 86, 16, 3.5, (0, 0, 0, 35), outline=None)
        z.poly([(x - 8, 36 + y), (x + 8, 36 + y), (x + 8, 70 + y), (x + 22, 72 + y), (x + 24, 84 + y),
                (x - 8, 84 + y)], rot, outline=rand)
        z.rrect(x - 10, 30 + y, x + 10, 40 + y, 4, fell, outline=(215, 204, 200, 255))
        z.rrect(x - 8, 82 + y, x + 24, 87 + y, 2, (93, 64, 55, 255), outline=None)
        z.ell(x + 2, 56 + y, 2, 2, (255, 255, 255, 200), outline=None)
    if math.sin(t * 6) > 0.8:
        for k in range(3):
            _flocke_zeichnen(z, 20 + k * 30, 92, 3, (144, 202, 249, 255), breite=0.8)


ZEICHNER["stiefel"] = _stiefel
ANIMIERT.add("stiefel")


def flocke_klein(groesse):
    """Kleine weiße Schneeflocke (für fallenden Schnee im Hintergrund)."""
    z = Zeichner(groesse)
    _flocke_zeichnen(z, 50, 50, 42, (90, 135, 185, 190), breite=10)
    _flocke_zeichnen(z, 50, 50, 42, (255, 255, 255, 245), breite=5.5)
    return z.fertig()


def menge_sprite(objekt, anzahl, groesse, farbe=None, t=0.0):
    """Rundes Bild mit `anzahl` gleichen Dingen zum Mitzählen (für Zähl-Shorts)."""
    basis = bild_sprite("leer", groesse, farbe, t)
    S = basis.width
    reihen = [anzahl] if anzahl <= 2 else [2, 1] if anzahl == 3 else ([anzahl - anzahl // 2, anzahl // 2] if anzahl <= 6
                                         else [anzahl - 2 * (anzahl // 3), anzahl // 3, anzahl // 3])
    feld = int(S * min(0.5, 0.7 / max(reihen), 0.68 / len(reihen)))  # passt immer in den Kreis
    f = rgb(farbe) if farbe else None
    z = Zeichner(feld)
    ZEICHNER[objekt](z, f if objekt in ("blume", "fisch") or objekt in FORMFARBE or objekt in FARBIG else None, t)
    ding = z.fertig()
    hoehe = len(reihen) * feld * 0.95
    y = (S - hoehe) / 2
    for n in reihen:
        x = (S - n * feld * 0.95) / 2
        for k in range(n):
            basis.alpha_composite(ding, (int(x + k * feld * 0.95), int(y)))
        y += feld * 0.95
    return basis


def zahl_sprite(zahl, groesse, farbe, objekt="moehre"):
    """Große Zahl + entsprechend viele Möhren (oder Punkte) zum Mitzählen."""
    f = rgb(farbe)
    B, H = int(groesse * 1.25), int(groesse)
    img = Image.new("RGBA", (B * 2, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([8, 16, B * 2 - 2, H * 2 - 2], radius=H * 0.2, fill=(0, 0, 0, 45))
    d.rounded_rectangle([0, 0, B * 2 - 10, H * 2 - 18], radius=H * 0.2, fill=WEISS, outline=f,
                        width=int(H * 0.05))
    fnt = schrift(H * 0.85)
    txt = str(zahl)
    bb = d.textbbox((0, 0), txt, font=fnt)
    d.text(((B * 2 - 10 - (bb[2] - bb[0])) / 2 - bb[0], H * 0.08 - bb[1]), txt, font=fnt, fill=f,
           stroke_width=int(H * 0.02), stroke_fill=mischen(f, (0, 0, 0, 255), 0.2))
    if zahl == 0:
        fnt2 = schrift(H * 0.16)
        d.text((B * 0.62, H * 1.42), "keine mehr!", font=fnt2, fill=(120, 120, 140, 255))
    else:
        reihen = 1 if zahl <= 5 else 2
        pro = min(5, zahl)
        feld = (B * 2 - 10) / 5.3
        z = Zeichner(int(feld / 2))
        if objekt == "punkt":
            z.ell(50, 50, 40, 40, f, outline=mischen(f, (0, 0, 0, 255), 0.25))
            z.ell(38, 38, 11, 11, (255, 255, 255, 150), outline=None)
        elif objekt == "schaf":
            _schaf_zeichnen(z, 56, 50, 1.45, augen_zu=False)
        elif objekt == "ei":
            _ei_zeichnen(z, 50, 50, 2.6)
        elif objekt in ZEICHNER and objekt != "moehre":
            ZEICHNER[objekt](z, None, 0.0)
        else:
            _moehre(z, None, 0, x=55, y=50, s=1.2, winkel=-60)
        m = z.fertig().resize((int(feld), int(feld)), Image.LANCZOS)
        for i in range(zahl):
            r, c = divmod(i, 5)
            n_reihe = pro if r == 0 else zahl - 5
            x0 = (B * 2 - 10 - n_reihe * feld) / 2 + c * feld
            y0 = H * (1.05 if reihen == 1 else 0.88) + r * feld * 0.85
            img.alpha_composite(m, (int(x0), int(y0)))
    return img.resize((B, H), Image.LANCZOS)


def _see(z, f, t):
    """Zugefrorener See im Winter: Eisfläche mit Glanz, Schneeufer, Tannen und rieselnde Flocken."""
    z.ell(50, 34, 50, 22, (225, 240, 252, 255), outline=None)            # Himmel/Horizont-Schimmer
    for x, h in ((14, 26), (26, 32), (80, 30), (90, 24)):                 # Tannen am Ufer
        for k in range(3):
            y = 50 - h + k * h / 3
            z.poly([(x, y), (x - 6 - k * 2, y + h / 3 + 2), (x + 6 + k * 2, y + h / 3 + 2)], (46, 125, 50, 255))
        z.poly([(x - 3, 50 - h), (x + 3, 50 - h + 3), (x - 5, 50 - h + 5)], (255, 255, 255, 230), outline=None)
    z.ell(50, 66, 49, 22, (250, 252, 255, 255))                            # Schneeufer
    z.ell(50, 66, 40, 15, (179, 229, 252, 255))                            # Eis
    z.ell(50, 66, 30, 9, (207, 239, 255, 255), outline=None)
    for k, (x0, y0) in enumerate(((30, 61), (52, 70), (64, 60))):          # Glanzstreifen auf dem Eis
        glanz = 140 + int(100 * max(0.0, math.sin(t * 2 + k * 2)))
        z.linie([(x0, y0), (x0 + 9, y0 - 2)], (255, 255, 255, glanz), 1.6)
    for k in range(7):                                                     # leise rieselnder Schnee
        fy = (k * 13 + t * 9) % 60
        fx = (k * 29 + 7) % 96 + 2 + math.sin(t * 1.5 + k) * 2
        z.ell(fx, fy, 1.9, 1.9, (255, 255, 255, 240), outline=(150, 190, 225, 255), breite=1)


ZEICHNER["see"] = _see
ANIMIERT.add("see")


def _kugel(z, f, t):
    """Glänzende Christbaumkugel am Zweig, die sanft pendelt."""
    farbe = (229, 57, 53, 255) if f is None else f
    w = math.sin(t * 2.2) * 6
    z.poly([(8, 22), (55, 14), (92, 22), (55, 21)], (46, 125, 50, 255))                  # Tannenzweig
    for x in range(16, 88, 8):
        z.linie([(x, 19 + (x - 50) ** 2 / 600), (x + 5, 25 + (x - 50) ** 2 / 600)], (27, 94, 32, 255), 1.6)
    ax, ay = 50, 20
    cx, cy = ax + w * 0.9, 62
    z.linie([(ax, ay), (cx, cy - 31)], (120, 120, 120, 255), 1.2)                       # Faden
    z.rrect(cx - 6, cy - 33, cx + 6, cy - 25, 2, (255, 193, 7, 255))                    # Kappe
    z.ell(cx, cy, 26, 26, farbe)
    z.ell(cx, cy + 2, 23.5, 5, mischen(farbe, (255, 215, 64, 255), 0.7), outline=None)    # Goldband
    for k in range(5):
        z.ell(cx - 16 + k * 8, cy + 2, 1.6, 1.6, (255, 255, 255, 230), outline=None)
    z.ell(cx - 10, cy - 12, 7, 4.5, (255, 255, 255, 170), outline=None, winkel=-35)     # Glanz
    z.ell(cx + 12, cy + 14, 2.5, 2.5, (255, 255, 255, 120), outline=None)
    funkel = 0.5 + 0.5 * math.sin(t * 5)
    z.stern(cx + 24, cy - 22, 4 + 2 * funkel, (255, 235, 59, 255), zacken=4, innen=0.35)


ZEICHNER["kugel"] = _kugel
ANIMIERT.add("kugel")


def _keks_form(form):
    """Plätzchen in einer Form (Stern, Herz, Mond, Kreis): Mürbeteig mit Rand, Zuckerguss-Punkten und Streuseln."""
    teig, rand = (232, 178, 102, 255), (196, 132, 62, 255)

    def umriss(r):
        if form == "stern":
            pts = []
            for k in range(10):
                a = math.radians(-90 + k * 36)
                rr = r if k % 2 == 0 else r * 0.48
                pts.append((50 + rr * math.cos(a), 52 + rr * math.sin(a)))
            return pts
        if form == "herz":
            return [(50 + r / 16 * 16 * math.sin(u) ** 3,
                     50 - r / 16 * (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u)))
                    for u in [k * 2 * math.pi / 72 for k in range(72)]]  # r ~ halbe Breite
        if form == "mond":
            # Sichel: Außenkreis (Mitte 50/50, Radius r) minus versetzter Innenkreis; Schnittpunkte exakt berechnet
            dx, dy, ir = r * 0.5, -r * 0.12, r * 0.82
            d = math.hypot(dx, dy)
            a = (r * r - ir * ir + d * d) / (2 * d)
            h = math.sqrt(max(0.0, r * r - a * a))
            mx, my = a * dx / d, a * dy / d
            p1 = (mx + h * dy / d, my - h * dx / d)
            p2 = (mx - h * dy / d, my + h * dx / d)
            oben, unten = (p1, p2) if p1[1] < p2[1] else (p2, p1)
            ta, tb = math.atan2(unten[1], unten[0]), math.atan2(oben[1], oben[0]) % (2 * math.pi)
            aussen = [(50 + r * math.cos(ta + (tb - ta) * k / 40), 50 + r * math.sin(ta + (tb - ta) * k / 40))
                      for k in range(41)]
            fa = math.atan2(oben[1] - dy, oben[0] - dx) % (2 * math.pi)
            fb = math.atan2(unten[1] - dy, unten[0] - dx) % (2 * math.pi)
            innen = [(50 + dx + ir * math.cos(fa + (fb - fa) * k / 40), 50 + dy + ir * math.sin(fa + (fb - fa) * k / 40))
                     for k in range(41)]
            return aussen + innen
        return [(50 + r * math.cos(math.radians(a)), 51 + r * math.sin(math.radians(a))) for a in range(0, 360, 6)]

    def zeichnen(z, f, t):
        hub = math.sin(t * 2.5) * 1.5
        if form == "mond":  # bei der Sichel ergäbe eine verkleinerte Innenschicht versetzte Spitzen
            z.poly([(x, y + hub) for x, y in umriss(38)], (236, 186, 112, 255))
        else:
            z.poly([(x, y + 2 + hub) for x, y in umriss(38)], rand)
            z.poly([(x, y + hub) for x, y in umriss(38)], teig)
            z.poly([(x, y + hub) for x, y in umriss(30)], (241, 196, 128, 255), outline=None)
        farben = [(229, 57, 53, 255), (67, 160, 71, 255), (30, 136, 229, 255), (255, 255, 255, 255), (253, 216, 53, 255)]
        punkte = {"stern": [(50, 34), (40, 54), (60, 54), (50, 60)], "herz": [(38, 38), (62, 38), (50, 52), (50, 66)],
                  "mond": [(30, 38), (26, 52), (30, 66), (40, 76)], "kreis": [(40, 40), (60, 42), (44, 60), (62, 60), (52, 51)]}[form]
        for k, (x, y) in enumerate(punkte):
            z.ell(x, y + hub, 2.6, 2.6, farben[k % len(farben)], outline=None)
        glanz = 120 + int(100 * max(0.0, math.sin(t * 3)))
        gx, gy = (24, 50) if form == "mond" else (40, 40)
        z.ell(gx, gy + hub, 4, 2, (255, 255, 255, glanz), outline=None, winkel=-30)
    return zeichnen


for _f in ("stern", "herz", "mond", "kreis"):
    ZEICHNER["keks_" + _f] = _keks_form(_f)
    ANIMIERT.add("keks_" + _f)


def _schachtel(z, f, t):
    """Offene Geschenkschachtel, deren Deckel auf- und zuklappt."""
    braun, dunkel = (215, 160, 98, 255), (176, 122, 66, 255)
    z.ell(50, 86, 34, 5, (0, 0, 0, 40), outline=None)
    z.poly([(20, 44), (80, 44), (76, 84), (24, 84)], braun)
    z.poly([(20, 44), (80, 44), (72, 38), (28, 38)], dunkel)
    for k in range(3):
        z.linie([(30 + k * 20, 50), (30 + k * 20, 78)], (196, 140, 80, 255), 1.2)
    auf = (math.sin(t * 2.2) + 1) / 2                     # 0 = zu, 1 = offen
    hy = 38 - auf * 14
    z.poly([(16, hy + 4), (84, hy + 4), (80, hy - 6), (20, hy - 6)], (229, 57, 53, 255))
    z.rrect(46, hy - 6, 54, hy + 4, 1, (255, 213, 79, 255))
    if auf > 0.6:
        z.stern(50, 30, 4 * auf, (255, 235, 59, 255), zacken=4, innen=0.35)


def _papier(z, f, t):
    """Rolle Geschenkpapier mit Sternen, die sich ein Stück abrollt."""
    rot = (229, 57, 53, 255)
    lang = 26 + 10 * (math.sin(t * 1.8) + 1) / 2
    z.poly([(28, 46), (28 + lang + 20, 46), (28 + lang + 24, 78), (28, 78)], rot)
    for k in range(int(lang / 12) + 1):
        z.stern(40 + k * 12, 62 + (k % 2) * 6 - 3, 3.2, (255, 235, 59, 255), zacken=5)
    z.rrect(14, 34, 34, 82, 4, rot)
    z.ell(24, 34, 10, 4, (198, 40, 40, 255))
    z.ell(24, 34, 4, 1.6, (255, 236, 179, 255), outline=None)
    for y in (46, 58, 70):
        z.stern(24, y, 3.2, (255, 235, 59, 255), zacken=5)


def _schleife(z, f, t):
    """Große Schleife auf einem Geschenk, die leicht wippt."""
    farbe = (233, 30, 99, 255) if f is None else f
    w = math.sin(t * 3) * 2
    z.rrect(22, 56, 78, 82, 3, (30, 136, 229, 255))
    z.rrect(45, 56, 55, 82, 1, farbe)
    z.ell(32, 46 - w, 17, 11, farbe, winkel=-15)
    z.ell(68, 46 - w, 17, 11, farbe, winkel=15)
    z.ell(32, 46 - w, 8, 4.5, mischen(farbe, (0, 0, 0, 255), 0.25), outline=None, winkel=-15)
    z.ell(68, 46 - w, 8, 4.5, mischen(farbe, (0, 0, 0, 255), 0.25), outline=None, winkel=15)
    z.poly([(46, 52), (38, 66), (44, 64)], farbe)
    z.poly([(54, 52), (62, 66), (56, 64)], farbe)
    z.ell(50, 50 - w * 0.5, 7, 6.5, farbe)


for _n, _fz in (("schachtel", _schachtel), ("papier", _papier), ("schleife", _schleife)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _pfuetze(z, f, t):
    """Geschmolzener Schneemann: Pfütze mit Mütze, Möhre und Kohleknöpfen, kleine Wellen und Tropfen."""
    z.ell(50, 70, 37, 13, (144, 202, 249, 255))
    z.ell(50, 70, 28, 8, (187, 222, 251, 255), outline=None)
    for k in range(2):
        r = ((t * 0.8 + k * 0.5) % 1) * 24
        z.ell(36, 70, r, r * 0.3, (0, 0, 0, 0), outline=(255, 255, 255, int(200 * (1 - r / 24))), breite=2)
    for x, y in ((40, 74), (48, 77), (30, 71)):                                  # Kohleknöpfe
        z.ell(x, y, 2.2, 2.2, (55, 55, 55, 255), outline=None)
    z.ell(30, 58, 15, 5, (229, 57, 53, 255))                                     # Mütze, umgekippt
    z.poly([(18, 58), (24, 42), (36, 40), (42, 58)], (229, 57, 53, 255))
    z.ell(33, 38, 4.5, 4.5, (255, 255, 255, 255))
    _moehre(z, f, t, x=66, y=64, s=0.5, winkel=-10)                              # Möhre
    tropfen = (t * 1.2) % 1
    z.ell(72, 30 + tropfen * 34, 2.6, 3.6, (144, 202, 249, 255), outline=(100, 160, 220, 255), breite=1)


ZEICHNER["pfuetze"] = _pfuetze
ANIMIERT.add("pfuetze")


def _kleid_wippen(t):
    return math.sin(t * 2.4) * 2


def _unterhemd(z, f, t):
    """Weißes Unterhemd mit Trägern."""
    d = _kleid_wippen(t)
    z.poly([(32, 22 + d), (40, 22 + d), (44, 34 + d), (56, 34 + d), (60, 22 + d), (68, 22 + d),
            (70, 44 + d), (72, 84 + d), (28, 84 + d), (30, 44 + d)], (250, 250, 250, 255))
    z.linie([(30, 76 + d), (70, 76 + d)], (144, 202, 249, 255), 2)
    z.stern(50, 56 + d, 5, (144, 202, 249, 255))


def _hose(z, f, t):
    """Blaue Hose mit Taschen, die leicht schwingt."""
    d = _kleid_wippen(t)
    blau = (30, 136, 229, 255)
    z.poly([(28, 18), (72, 18), (78, 86 + d), (56, 86 + d), (50, 40), (44, 86 - d), (22, 86 - d)], blau)
    z.rrect(28, 16, 72, 24, 2, (21, 101, 192, 255))
    z.linie([(36, 26), (42, 34)], (21, 101, 192, 255), 1.6)
    z.linie([(64, 26), (58, 34)], (21, 101, 192, 255), 1.6)
    z.ell(50, 20, 2, 2, (255, 213, 79, 255), outline=None)


def _pulli(z, f, t):
    """Kuscheliger Pulli mit Streifen und Stern."""
    d = _kleid_wippen(t)
    farbe = (67, 160, 71, 255)
    z.poly([(36, 20), (64, 20), (84, 30), (90, 74 + d), (78, 76 + d), (72, 44), (72, 84), (28, 84), (28, 44), (22, 76 - d), (10, 74 - d), (16, 30)], farbe)
    z.ell(50, 21, 9, 4, (46, 125, 50, 255))
    for y in (66, 74):
        z.linie([(29, y), (71, y)], (255, 255, 255, 220), 2)
    z.stern(50, 44, 7, (255, 235, 59, 255))


def _socken(z, f, t):
    """Zwei geringelte Socken, die abwechselnd hüpfen."""
    for k, x in enumerate((30, 58)):
        h = max(0.0, math.sin(t * 5 + k * math.pi)) * 5
        farbe = (229, 57, 53, 255)
        z.poly([(x, 20 - h), (x + 16, 20 - h), (x + 16, 62 - h), (x + 26, 70 - h), (x + 26, 82 - h), (x + 2, 82 - h), (x, 70 - h)], farbe)
        for y in (30, 42, 54):
            z.linie([(x + 1, y - h), (x + 15, y - h)], (255, 255, 255, 230), 2.4)
        z.rrect(x - 1, 16 - h, x + 17, 22 - h, 2, (255, 255, 255, 255))


def _jacke(z, f, t):
    """Gelbe Winterjacke mit Reißverschluss und Kapuze."""
    d = _kleid_wippen(t)
    gelb = (255, 193, 7, 255)
    z.ell(50, 22, 14, 9, (255, 160, 0, 255))
    z.poly([(34, 24), (66, 24), (84, 34), (90, 78 + d), (78, 80 + d), (72, 48), (72, 86), (28, 86), (28, 48), (22, 80 - d), (10, 78 - d), (16, 34)], gelb)
    z.linie([(50, 26), (50, 86)], (120, 90, 20, 255), 1.6)
    z.rrect(47, 40 + d, 53, 48 + d, 1.5, (180, 180, 180, 255))
    for y in (56, 70):
        z.rrect(32, y, 44, y + 6, 1.5, (255, 160, 0, 255))
        z.rrect(56, y, 68, y + 6, 1.5, (255, 160, 0, 255))


for _n, _fz in (("unterhemd", _unterhemd), ("hose", _hose), ("pulli", _pulli), ("socken", _socken), ("jacke", _jacke)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _auto(z, f, t):
    """Kleines rundes Auto, das auf der Straße wippt."""
    farbe = (30, 136, 229, 255) if f is None else f
    w = abs(math.sin(t * 6)) * 1.5
    z.poly([(30, 46 - w), (36, 30 - w), (64, 30 - w), (72, 46 - w)], farbe)
    z.rrect(12, 44 - w, 88, 66 - w, 8, farbe)
    z.poly([(38, 44 - w), (41, 34 - w), (49, 34 - w), (49, 44 - w)], (200, 230, 255, 255))
    z.poly([(53, 44 - w), (53, 34 - w), (61, 34 - w), (66, 44 - w)], (200, 230, 255, 255))
    z.ell(85, 52 - w, 3, 2.5, (255, 235, 59, 255))
    for x in (30, 70):
        z.ell(x, 68, 9, 9, (55, 55, 55, 255))
        z.ell(x, 68, 3.5, 3.5, (200, 200, 200, 255), outline=None)


def _flugzeug(z, f, t):
    """Kleines Propellerflugzeug in Seitenansicht, das durch die Luft schaukelt."""
    farbe = (229, 57, 53, 255) if f is None else f
    dy = math.sin(t * 2) * 4
    z.poly([(64, 50 + dy), (76, 30 + dy), (82, 30 + dy), (80, 52 + dy)], farbe)          # Leitwerk
    z.ell(48, 54 + dy, 32, 10, farbe)                                                  # Rumpf
    z.poly([(40, 56 + dy), (58, 56 + dy), (50, 74 + dy), (42, 74 + dy)], (255, 193, 7, 255))  # Flügel
    z.ell(30, 50 + dy, 6, 4.5, (200, 230, 255, 255))                                   # Cockpit
    for x in (44, 54, 64):
        z.ell(x, 51 + dy, 2.4, 2.4, (200, 230, 255, 255))
    prop = abs(math.sin(t * 20)) * 10 + 2
    z.ell(15, 54 + dy, 2, prop, (90, 90, 90, 255), outline=None)
    z.ell(16, 54 + dy, 3, 3, (60, 60, 60, 255))


for _n, _fz in (("auto", _auto), ("flugzeug", _flugzeug)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _apfel(z, f, t):
    """Glänzender Apfel mit Stiel und Blatt, der leicht wippt (Farbe wählbar: rot, grün, gelb)."""
    farbe = (229, 57, 53, 255) if f is None else f
    dy = math.sin(t * 3) * 1.5
    z.ell(37, 56 + dy, 22, 24, farbe)
    z.ell(63, 56 + dy, 22, 24, farbe)
    z.ell(50, 57 + dy, 23, 24, farbe, outline=None)
    z.linie([(50, 36 + dy), (52, 22 + dy)], (109, 76, 65, 255), 2.4)
    z.ell(62, 25 + dy, 9, 4.5, (67, 160, 71, 255), winkel=-25)
    z.ell(36, 44 + dy, 6, 9, (255, 255, 255, 150), outline=None, winkel=-20)


ZEICHNER["apfel"] = _apfel
ANIMIERT.add("apfel")
FARBIG = {"apfel"}  # Bilder, deren Farbe frei gewählt werden kann (ohne Strophenfarbe wie bei FORMFARBE)


def _regen(z, f, t):
    """Regenwolke mit fallenden Tropfen und einer kleinen Pfütze."""
    z.ell(50, 80, 30, 6, (144, 202, 249, 255))
    for k in range(8):
        x = 26 + (k * 7) % 50
        y = 50 + ((t * 40 + k * 13) % 26)
        z.ell(x, y, 2.2, 3.4, (66, 165, 245, 255), outline=(30, 136, 229, 255), breite=1)
    for x, y, r in ((34, 34, 14), (52, 28, 17), (70, 35, 13), (50, 40, 20)):
        z.ell(x, y, r, r * 0.8, (176, 190, 197, 255), outline=None)
    z.ell(50, 40, 32, 10, (176, 190, 197, 255), outline=None)
    z.ell(42, 26, 6, 3, (255, 255, 255, 120), outline=None)


def _wind(z, f, t):
    """Wind: geschwungene Luftlinien, ein Blatt und ein Drachen, die durch die Luft wirbeln."""
    for k, y in enumerate((34, 50, 66)):
        ph = t * 3 + k
        pts = [(14 + i * 6, y + 4 * math.sin(i * 0.6 + ph)) for i in range(12)]
        z.linie(pts, (144, 202, 249, 255), 2.6)
        ex, ey = pts[-1]
        z.linie([(ex, ey), (ex + 3, ey - 5), (ex - 2, ey - 8)], (144, 202, 249, 255), 2.6)
    bx, by = 30 + (t * 20) % 40, 46 + math.sin(t * 4) * 8
    z.ell(bx, by, 6, 3.5, (255, 143, 0, 255), winkel=t * 120 % 360)
    dx, dy = 72 + math.sin(t * 2) * 4, 24 + math.cos(t * 2) * 3
    z.poly([(dx, dy - 10), (dx + 8, dy), (dx, dy + 12), (dx - 8, dy)], (229, 57, 53, 255))
    z.linie([(dx, dy - 10), (dx, dy + 12)], (255, 235, 59, 255), 1.4)
    z.linie([(dx, dy + 12), (dx - 4, dy + 22), (dx + 2, dy + 30), (dx - 3, dy + 40)], (90, 90, 90, 255), 1.2)


for _n, _fz in (("regen", _regen), ("wind", _wind)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _honig(z, f, t):
    """Honigtopf mit tropfendem Honig und einer kleinen Biene."""
    z.ell(50, 86, 26, 5, (0, 0, 0, 40), outline=None)
    z.ell(50, 60, 28, 26, (255, 179, 0, 255))
    z.rrect(26, 30, 74, 40, 4, (230, 150, 0, 255))
    z.rrect(30, 56, 70, 72, 3, (255, 248, 225, 255))
    z.linie([(36, 62), (64, 62)], (230, 150, 0, 255), 1.4)
    z.linie([(40, 67), (60, 67)], (230, 150, 0, 255), 1.4)
    tropfen = (t * 0.8) % 1
    z.ell(36, 41 + tropfen * 10, 3, 4 + tropfen * 3, (255, 193, 7, 255), outline=None)
    z.ell(36, 42, 4, 3, (255, 193, 7, 255), outline=None)
    bx, by = 76 + math.sin(t * 3) * 6, 24 + math.cos(t * 3) * 4
    z.ell(bx - 3, by - 5, 4, 3, (220, 240, 255, 230), outline=(150, 180, 210, 255), breite=1)
    z.ell(bx + 3, by - 5, 4, 3, (220, 240, 255, 230), outline=(150, 180, 210, 255), breite=1)
    z.ell(bx, by, 6, 4.5, (255, 213, 0, 255))
    for dx in (-2, 2):
        z.linie([(bx + dx, by - 4), (bx + dx, by + 4)], (40, 40, 40, 255), 1.4)


def _tatze(z, f, t):
    """Zwei Bärentatzen-Abdrücke, die nacheinander erscheinen."""
    braun = (121, 85, 72, 255)
    for k, (x, y) in enumerate(((36, 64), (64, 38))):
        sicht = min(1.0, max(0.0, ((t * 0.9) % 2) - k * 0.6) * 3)
        if sicht <= 0:
            continue
        a = int(255 * sicht)
        farbe = braun[:3] + (a,)
        z.ell(x, y + 6, 13, 11, farbe, outline=None)
        for dx, dy in ((-12, -8), (-4, -14), (5, -14), (13, -8)):
            z.ell(x + dx, y + dy, 4.5, 5.5, farbe, outline=None)


def _zug(z, f, t):
    """Kleine bunte Lok mit Wagen, Dampfwolken und drehenden Rädern."""
    z.rrect(6, 78, 94, 81, 1, (141, 110, 99, 255), outline=None)
    z.rrect(58, 48, 90, 72, 4, (67, 160, 71, 255))
    z.rrect(62, 52, 72, 60, 2, (200, 230, 255, 255))
    z.rrect(76, 52, 86, 60, 2, (200, 230, 255, 255))
    z.rrect(12, 46, 50, 72, 4, (229, 57, 53, 255))
    z.rrect(30, 30, 50, 50, 3, (229, 57, 53, 255))
    z.rrect(34, 34, 46, 44, 2, (200, 230, 255, 255))
    z.rrect(14, 34, 22, 46, 2, (60, 60, 60, 255))
    z.ell(12, 64, 4, 3, (255, 235, 59, 255))
    for x in (20, 40, 66, 82):
        z.ell(x, 74, 6, 6, (60, 60, 60, 255))
        w = t * 6
        z.linie([(x, 74), (x + 4 * math.cos(w), 74 + 4 * math.sin(w))], (200, 200, 200, 255), 1.4)
    for k in range(3):
        a = (t * 0.9 + k / 3) % 1
        z.ell(18 + a * 10, 28 - a * 20, 4 + a * 5, 3 + a * 4, (230, 230, 230, int(230 * (1 - a))), outline=None)


for _n, _fz in (("honig", _honig), ("tatze", _tatze), ("zug", _zug)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _ampelmann(z, cx, cy, farbe, gehen):
    """Kleines Ampelmännchen: stehend (Arme seitlich) oder gehend (Schritt)."""
    z.ell(cx, cy - 9, 3.2, 3.2, farbe, outline=None)
    z.poly([(cx - 3.5, cy - 5), (cx + 3.5, cy - 5), (cx + 3, cy + 4), (cx - 3, cy + 4)], farbe, outline=None)
    if gehen:
        z.linie([(cx - 1, cy + 4), (cx - 6, cy + 11)], farbe, 2.6)
        z.linie([(cx + 1, cy + 4), (cx + 6, cy + 11)], farbe, 2.6)
        z.linie([(cx - 3, cy - 3), (cx - 7, cy + 2)], farbe, 2.2)
        z.linie([(cx + 3, cy - 3), (cx + 7, cy - 6)], farbe, 2.2)
    else:
        z.linie([(cx - 2, cy + 4), (cx - 2, cy + 11)], farbe, 2.6)
        z.linie([(cx + 2, cy + 4), (cx + 2, cy + 11)], farbe, 2.6)
        z.linie([(cx - 3.5, cy - 4), (cx - 7, cy + 3)], farbe, 2.2)
        z.linie([(cx + 3.5, cy - 4), (cx + 7, cy + 3)], farbe, 2.2)


def _ampel_zeichnen(z, zustand, t):
    """Fußgängerampel: zustand 'rot', 'gruen' oder 'wechsel' (schaltet langsam um)."""
    if zustand == "wechsel":
        zustand = "rot" if (t % 4) < 2 else "gruen"
    z.rrect(47, 66, 53, 94, 1, (120, 120, 120, 255))
    rot_an, gruen_an = zustand == "rot", zustand == "gruen"
    if rot_an:
        z.ell(50, 24, 18, 18, (255, 120, 120, 255), outline=None)
    if gruen_an:
        z.ell(50, 53, 18, 18, (130, 240, 150, 255), outline=None)
    z.rrect(32, 8, 68, 70, 7, (55, 71, 79, 255))
    z.ell(50, 24, 13, 13, (25, 30, 34, 255))
    z.ell(50, 53, 13, 13, (25, 30, 34, 255))
    _ampelmann(z, 50, 24, (255, 61, 61, 255) if rot_an else (60, 66, 70, 255), False)
    _ampelmann(z, 50, 53, (80, 230, 110, 255) if gruen_an else (60, 66, 70, 255), True)


for _n, _zu in (("ampel", "wechsel"), ("ampel_rot", "rot"), ("ampel_gruen", "gruen")):
    ZEICHNER[_n] = (lambda zu: (lambda z, f, t: _ampel_zeichnen(z, zu, t)))(_zu)
    ANIMIERT.add(_n)


def _maus(z, f, t):
    """Kleine graue Maus auf Zehenspitzen, die leise schleicht (wippt) und mit den Schnurrhaaren zuckt."""
    grau, rosa = (176, 190, 197, 255), (248, 187, 208, 255)
    dx = math.sin(t * 2) * 3
    z.ell(50 + dx, 84, 22, 4, (0, 0, 0, 35), outline=None)
    z.linie([(70 + dx, 70), (84 + dx, 62), (88 + dx, 50), (84 + dx, 42)], (144, 164, 174, 255), 2.2)
    z.ell(54 + dx, 66, 20, 15, grau)
    z.ell(34 + dx, 56, 14, 12, grau)
    z.ell(28 + dx, 42, 8, 8, grau)
    z.ell(28 + dx, 42, 4.5, 4.5, rosa, outline=None)
    z.ell(42 + dx, 44, 8, 8, grau)
    z.ell(42 + dx, 44, 4.5, 4.5, rosa, outline=None)
    z.ell(30 + dx, 55, 2.2, 2.6, LINIE, outline=None)
    z.ell(30.6 + dx, 54.2, 0.8, 0.8, (255, 255, 255, 255), outline=None)
    z.ell(21 + dx, 60, 2.6, 2.2, rosa)
    zuck = math.sin(t * 9) * 1.2
    for dy in (-2, 2):
        z.linie([(22 + dx, 60 + dy), (12 + dx, 58 + dy * 2 + zuck)], (120, 120, 120, 255), 0.8)
    z.ell(26 + dx, 64, 3, 1.6, (255, 150, 170, 200), outline=None)
    for x in (44, 62):
        z.ell(x + dx, 80, 4, 2.5, rosa)


ZEICHNER["maus"] = _maus
ANIMIERT.add("maus")


def _vogel(z, f, t):
    """Kleiner runder Vogel, der mit den Flügeln schlägt."""
    farbe = (66, 165, 245, 255) if f is None else f
    dy = math.sin(t * 4) * 3
    schlag = math.sin(t * 12) * 10
    z.poly([(66, 52 + dy), (86, 44 + dy), (84, 60 + dy)], farbe)
    z.ell(52, 54 + dy, 22, 18, farbe)
    z.ell(46, 60 + dy, 12, 9, (255, 255, 255, 230), outline=None)
    z.ell(60, 34 + dy - schlag * 0.6, 17, 7, mischen(farbe, (0, 0, 0, 255), 0.15), winkel=-55 - schlag * 2)
    for x in (46, 56):
        z.linie([(x, 71 + dy), (x, 80 + dy), (x + 4, 82 + dy)], (255, 167, 38, 255), 1.8)
    z.ell(38, 46 + dy, 4, 4.5, (255, 255, 255, 255))
    z.ell(37, 46.5 + dy, 2, 2.4, LINIE, outline=None)
    z.poly([(28, 52 + dy), (18, 55 + dy), (28, 58 + dy)], (255, 167, 38, 255))


def _schmetterling(z, f, t):
    """Bunter Schmetterling, der mit den Flügeln klappt."""
    klapp = 0.55 + 0.45 * abs(math.cos(t * 5))
    dy = math.sin(t * 2.5) * 4
    for seite in (-1, 1):
        z.ell(50 + seite * 15 * klapp, 42 + dy, 16 * klapp, 15, (236, 64, 122, 255))
        z.ell(50 + seite * 12 * klapp, 64 + dy, 11 * klapp, 11, (255, 167, 38, 255))
        z.ell(50 + seite * 17 * klapp, 42 + dy, 5 * klapp, 5, (255, 235, 59, 255), outline=None)
    z.ell(50, 54 + dy, 4, 18, LINIE, outline=None)
    z.linie([(49, 37 + dy), (42, 24 + dy)], LINIE, 1.4)
    z.linie([(51, 37 + dy), (58, 24 + dy)], LINIE, 1.4)
    z.ell(42, 24 + dy, 2, 2, LINIE, outline=None)
    z.ell(58, 24 + dy, 2, 2, LINIE, outline=None)


for _n, _fz in (("vogel", _vogel), ("schmetterling", _schmetterling)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _note(z, x, y, s, farbe):
    """Kleine Achtelnote als Deko für Musikinstrumente."""
    z.ell(x, y, 3.2 * s, 2.4 * s, farbe, outline=None, winkel=-20)
    z.linie([(x + 2.8 * s, y - 0.5 * s), (x + 2.8 * s, y - 11 * s)], farbe, 1.2 * s)
    z.linie([(x + 2.8 * s, y - 11 * s), (x + 6.5 * s, y - 7 * s)], farbe, 1.2 * s)


def _noten_deko(z, t, farbe=(94, 53, 177, 255)):
    for k, (x, y) in enumerate(((16, 30), (84, 24), (86, 70))):
        a = t * 3 + k * 2.1
        _note(z, x, y + 3 * math.sin(a), 1.0 + 0.12 * math.sin(a * 2), farbe)


def _trommel(z, f, t):
    """Rote Kindertrommel mit Zickzack-Schnur und zwei Schlägeln, die abwechselnd tippen."""
    farbe = (229, 57, 53, 255) if f is None else f
    hell = (255, 248, 225, 255)
    z.rrect(24, 44, 76, 78, 4, farbe)
    z.ell(50, 78, 26, 6, farbe)
    z.rrect(24, 44, 76, 78, 4, farbe, outline=None)
    for x in range(26, 74, 8):
        z.linie([(x, 48), (x + 4, 74), (x + 8, 48)], (255, 214, 64, 255), 1.3)
    z.rrect(23, 72, 77, 78, 2, (255, 214, 64, 255))
    z.ell(50, 44, 26, 7, hell)
    for seite, phase in ((-1, 0.0), (1, math.pi)):
        h = max(0.0, math.sin(t * 7 + phase)) * 8
        x0, y0 = 50 + seite * 12, 40 - h
        x1, y1 = 50 + seite * 30, 18 - h
        z.linie([(x0, y0), (x1, y1)], (141, 110, 99, 255), 2.2)
        z.ell(x0, y0, 3.4, 3.4, (255, 214, 64, 255))
    _noten_deko(z, t)


def _floete(z, f, t):
    """Blockflöte aus hellem Holz mit Grifflöchern, die leicht schaukelt."""
    w = math.sin(t * 2.5) * 4 - 35
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 50
        return (50 + x * c - y * si, 50 + x * si + y * c)
    holz, rand = (255, 204, 128, 255), (191, 128, 64, 255)
    z.poly([R(16, 46), R(78, 45), R(78, 55), R(16, 54)], holz, outline=LINIE)
    z.poly([R(78, 43), R(88, 41), R(88, 59), R(78, 57)], holz, outline=LINIE)
    z.poly([R(10, 47), R(18, 46), R(18, 54), R(10, 52)], (161, 110, 70, 255), outline=LINIE)
    z.poly([R(22, 46), R(28, 46), R(28, 49), R(22, 49)], (90, 60, 40, 255), outline=None)
    for k in range(6):
        x, y = R(36 + k * 7, 50)
        z.ell(x, y, 1.9, 1.9, (110, 70, 40, 255), outline=None)
    z.linie([R(60, 46), R(60, 54)], rand, 0.8)
    _noten_deko(z, t, (30, 136, 229, 255))


def _klavier(z, f, t):
    """Kleines Spielzeugklavier mit weißen und schwarzen Tasten; eine Taste wird gerade gedrückt."""
    farbe = (236, 64, 122, 255) if f is None else f
    z.rrect(12, 30, 88, 74, 6, farbe)
    z.ell(26, 38, 3, 3, (255, 235, 59, 255))
    z.ell(36, 38, 3, 3, (102, 187, 106, 255))
    z.ell(46, 38, 3, 3, (66, 165, 245, 255))
    n = 8
    b = 68 / n
    gedrueckt = int(t * 3) % n
    for i in range(n):
        x0 = 16 + i * b
        tief = 2 if i == gedrueckt else 0
        z.rrect(x0, 46 + tief, x0 + b, 70, 1.5, (235, 235, 235, 255) if tief else WEISS)
    for i in (0, 1, 3, 4, 5):
        x = 16 + (i + 1) * b
        z.rrect(x - 2.6, 46, x + 2.6, 60, 1, (50, 40, 45, 255), outline=None)
    for x in (20, 80):
        z.rrect(x - 3, 74, x + 3, 84, 1.5, mischen(farbe, (0, 0, 0, 255), 0.25))
    _noten_deko(z, t)


for _n, _fz in (("trommel", _trommel), ("floete", _floete), ("klavier", _klavier)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _hoehle(z, f, t):
    """Felshöhle im Schnee; drinnen schläft ein Bär (nur Ohren und Rücken), kleine Zzz steigen auf."""
    fels, rand = (141, 128, 120, 255), (93, 82, 76, 255)
    z.poly([(8, 82), (14, 50), (28, 30), (50, 22), (72, 28), (88, 48), (92, 82)], fels, outline=rand)
    z.poly([(20, 40), (32, 27), (50, 21), (68, 26), (80, 40), (64, 32), (50, 29), (34, 33)], (227, 242, 253, 255), outline=None)
    z.ell(50, 70, 24, 22, (62, 49, 46, 255), outline=None)
    z.poly([(24, 82), (24, 70), (76, 70), (76, 82)], (62, 49, 46, 255), outline=None)
    atem = math.sin(t * 2) * 1.2
    braun = (121, 85, 72, 255)
    z.ell(57, 76 - atem * 0.5, 17, 8 + atem, braun)
    for x in (31, 45):
        z.ell(x, 63, 3.6, 3.6, braun)
        z.ell(x, 63, 1.6, 1.6, (215, 168, 140, 255), outline=None)
    z.ell(38, 71, 10, 8.5, braun)
    z.ell(36, 75, 4.5, 3.2, (215, 168, 140, 255), outline=None)
    z.ell(36, 73.5, 1.6, 1.1, LINIE, outline=None)
    for x in (33.5, 42.5):
        z.linie([(x - 2, 68.5), (x, 69.5), (x + 2, 68.5)], LINIE, 0.9)
    z.poly([(4, 84), (30, 79), (50, 82), (72, 78), (96, 84), (96, 92), (4, 92)], (227, 242, 253, 255))
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        s = 0.6 + ph * 0.8
        x, y = 60 + ph * 22 + k * 2, 56 - ph * 40
        g = schrift(int(9 * s * z.u))
        z.d.text(z.P(x, y), "z", font=g, fill=(255, 255, 255, int(255 * (1 - ph))), anchor="mm",
                 stroke_width=max(1, int(0.6 * z.u)), stroke_fill=(57, 73, 171, int(255 * (1 - ph))))


def _igel(z, f, t):
    """Kleiner Igel, der eingekuschelt in einem Laubhaufen schläft."""
    atem = math.sin(t * 2) * 1.0
    for k, (x, y, w, farbe) in enumerate(((22, 74, 20, (230, 81, 0, 255)), (40, 80, -15, (251, 140, 0, 255)),
                                          (62, 80, 25, (192, 57, 43, 255)), (80, 74, -30, (255, 179, 0, 255)),
                                          (30, 84, 60, (255, 160, 0, 255)), (70, 85, -60, (216, 67, 21, 255)))):
        z.ell(x, y, 11, 5, farbe, winkel=w)
    stacheln = (109, 76, 65, 255)
    pts = []
    for i in range(23):
        a = math.pi + i * math.pi / 22
        r = 26 + atem if i % 2 == 0 else 21 + atem
        pts.append((52 + r * math.cos(a), 66 + r * 0.8 * math.sin(a)))
    z.poly(pts + [(76, 70), (28, 70)], stacheln)
    z.ell(28, 64, 10, 7, (215, 168, 140, 255))
    z.ell(18.5, 66, 2.2, 1.8, LINIE, outline=None)
    z.linie([(24, 61), (28, 62)], LINIE, 0.9)
    z.ell(32, 59, 2.4, 2.4, (215, 168, 140, 255))
    for k in range(2):
        ph = (t * 0.6 + k / 2) % 1.0
        x, y = 66 + ph * 16, 40 - ph * 24
        g = schrift(int(8 * (0.6 + ph * 0.7) * z.u))
        z.d.text(z.P(x, y), "z", font=g, fill=(255, 255, 255, int(255 * (1 - ph))), anchor="mm",
                 stroke_width=max(1, int(0.6 * z.u)), stroke_fill=(57, 73, 171, int(255 * (1 - ph))))


for _n, _fz in (("hoehle", _hoehle), ("igel", _igel)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _wellen(z, t, y=82, farbe=(66, 165, 245, 255)):
    pts = [(0, 100)]
    for i in range(41):
        x = i * 2.5
        pts.append((x, y + 2.2 * math.sin(x * 0.18 + t * 3)))
    pts.append((100, 100))
    z.poly(pts, farbe, outline=None)


def _muschel(z, f, t):
    """Rosa Jakobsmuschel mit Rillen am Strand, die kurz glitzert."""
    farbe = (248, 187, 208, 255) if f is None else f
    rand = (216, 120, 150, 255)
    z.poly([(40, 74), (60, 74), (56, 82), (44, 82)], farbe, outline=LINIE)
    pts = [(50 + 34 * math.cos(math.radians(a)), 74 - 34 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    z.poly(pts, farbe)
    for a in range(18, 180, 18):
        z.linie([(50, 76), (50 + 31 * math.cos(math.radians(a)), 74 - 31 * math.sin(math.radians(a)))], rand, 1.0)
    z.ell(38, 54, 3, 5, (255, 255, 255, 200), outline=None, winkel=30)
    s = 3 * max(0.0, math.sin(t * 3))
    if s > 0.2:
        z.stern(70, 40, s, (255, 255, 255, 255))


def _schiff(z, f, t):
    """Kleines Segelschiff, das auf den Wellen schaukelt."""
    farbe = (229, 57, 53, 255) if f is None else f
    w = math.sin(t * 2.5) * 6
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 70
        return (50 + x * c - y * si, 70 + x * si + y * c)
    z.linie([R(50, 70), R(50, 18)], (109, 76, 65, 255), 1.8)
    z.poly([R(52, 20), R(52, 62), R(80, 62)], WEISS)
    z.poly([R(48, 26), R(48, 62), R(26, 62)], (255, 241, 118, 255))
    z.poly([R(50, 18), R(62, 22), R(50, 26)], (30, 136, 229, 255), outline=None)
    z.poly([R(18, 64), R(84, 64), R(74, 78), R(28, 78)], farbe)
    for x in (38, 50, 62):
        z.ell(*R(x, 71), 2.5, 2.5, (200, 230, 255, 255))
    _wellen(z, t)


def _seestern(z, f, t):
    """Orangefarbener Seestern mit Punkten, der freundlich winkt (dreht sich ein wenig)."""
    farbe = (255, 138, 101, 255) if f is None else f
    d = -90 + math.sin(t * 2) * 8
    pts = []
    for i in range(10):
        rr = 36 if i % 2 == 0 else 15
        a = math.radians(d + i * 36)
        pts.append((50 + rr * math.cos(a), 52 + rr * math.sin(a)))
    z.poly(pts, farbe)
    for i in range(5):
        a = math.radians(d + i * 72)
        for r in (14, 24):
            z.ell(50 + r * math.cos(a), 52 + r * math.sin(a), 1.8, 1.8, mischen(farbe, WEISS, 0.5), outline=None)
    z.ell(45, 50, 2.2, 2.6, LINIE, outline=None)
    z.ell(55, 50, 2.2, 2.6, LINIE, outline=None)
    z.linie([(45, 57), (50, 60), (55, 57)], LINIE, 1.1)


for _n, _fz in (("muschel", _muschel), ("schiff", _schiff), ("seestern", _seestern)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


SPUR = (93, 64, 55, 255)


def _schnee_grund(z):
    z.ell(50, 60, 46, 34, (227, 242, 253, 255), outline=None)


def _pfote(z, x, y, s=1.0, zehen=4, w=0.0):
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(dx, dy):
        return (x + (dx * c - dy * si) * s, y + (dx * si + dy * c) * s)
    z.ell(*R(0, 2), 4.2 * s, 3.6 * s, SPUR, outline=None, winkel=w)
    for k in range(zehen):
        a = math.radians(-150 + k * (120 / max(1, zehen - 1)))
        z.ell(*R(6 * math.cos(a), 6 * math.sin(a) - 1), 1.7 * s, 2.0 * s, SPUR, outline=None)


def _katzenspur(z, f, t):
    """Kleine Katzenpfoten im Schnee, schnurgerade hintereinander."""
    _schnee_grund(z)
    for x, y in ((44, 84), (56, 68), (44, 52), (56, 36)):
        _pfote(z, x, y, 1.05)


def _hasenspur(z, f, t):
    """Hasenspur im Schnee: zwei lange Hinterpfoten vorn nebeneinander, zwei kleine Vorderpfoten dahinter."""
    _schnee_grund(z)
    for ox, oy in ((-12, 26), (12, -8)):
        for x in (-6, 6):
            z.ell(50 + ox + x, 40 + oy, 3.2, 7, SPUR, outline=None, winkel=-15)
        z.ell(50 + ox - 1, 54 + oy, 2.4, 2.8, SPUR, outline=None)
        z.ell(50 + ox - 3, 61 + oy, 2.4, 2.8, SPUR, outline=None)


def _vogelspur(z, f, t):
    """Vogelspuren im Schnee: kleine Dreizack-Abdrücke paarweise."""
    _schnee_grund(z)
    for k, (x, y) in enumerate(((40, 84), (58, 76), (42, 60), (60, 52), (44, 36))):
        for a in (-25, 0, 25):
            r = math.radians(a - 90)
            z.linie([(x, y), (x + 7 * math.cos(r), y + 7 * math.sin(r))], SPUR, 1.3)
        z.linie([(x, y), (x, y + 3.5)], SPUR, 1.3)


for _n, _fz in (("katzenspur", _katzenspur), ("hasenspur", _hasenspur), ("vogelspur", _vogelspur)):
    ZEICHNER[_n] = _fz


def _amsel(z, f, t):
    """Schwarze Amsel mit orangem Schnabel (Vogel-Zeichnung in Schwarz)."""
    _vogel(z, (55, 55, 62, 255), t)
    dy = math.sin(t * 4) * 3
    z.ell(46, 60 + dy, 12.5, 9.5, (55, 55, 62, 255), outline=None)


def _spatz(z, f, t):
    """Kleiner brauner Spatz."""
    _vogel(z, (141, 110, 99, 255), t)


def _meise(z, f, t):
    """Blaumeise: blau mit gelbem Bauch."""
    _vogel(z, (30, 136, 229, 255), t)
    dy = math.sin(t * 4) * 3
    z.ell(46, 60 + dy, 12, 9, (255, 235, 59, 255), outline=None)


def _vogelhaus(z, f, t):
    """Vogelhäuschen aus Holz mit Schnee auf dem Dach und Körnern; ein Körnchen hüpft."""
    holz, dunkel = (188, 130, 80, 255), (141, 92, 52, 255)
    z.rrect(47, 62, 53, 92, 1, dunkel)
    z.rrect(24, 54, 76, 64, 2, holz)
    z.rrect(28, 38, 32, 56, 1, dunkel)
    z.rrect(68, 38, 72, 56, 1, dunkel)
    z.poly([(16, 40), (50, 16), (84, 40)], (198, 40, 40, 255))
    z.poly([(22, 36), (50, 16), (78, 36), (70, 32), (50, 22), (30, 32)], (227, 242, 253, 255), outline=None)
    rng = random.Random(4)
    for _ in range(14):
        z.ell(rng.uniform(32, 68), rng.uniform(51, 54), 1.6, 1.1, (230, 190, 90, 255), outline=None)
    h = abs(math.sin(t * 4)) * 6
    z.ell(56, 50 - h, 1.6, 1.1, (230, 190, 90, 255), outline=None)


def _meisenknoedel(z, f, t):
    """Meisenknödel mit Körnern im grünen Netz, der an einem Ast leicht schaukelt."""
    w = math.sin(t * 2) * 6
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 18
        return (50 + x * c - y * si, 18 + x * si + y * c)
    z.linie([(14, 18), (86, 16)], (121, 85, 72, 255), 3.0)
    z.linie([R(50, 18), R(50, 34)], (90, 90, 90, 255), 1.0)
    cx, cy = R(50, 56)
    z.ell(cx, cy, 20, 20, (215, 175, 110, 255))
    rng = random.Random(7)
    for _ in range(40):
        a, r = rng.uniform(0, 6.28), rng.uniform(0, 17)
        z.ell(cx + r * math.cos(a), cy + r * math.sin(a), 1.4, 1.0, rng.choice([(150, 105, 50, 255), (240, 210, 130, 255), (90, 70, 50, 255)]), outline=None)
    for k in range(-2, 3):
        z.linie([(cx + k * 7, cy - 19 + abs(k) * 1.5), (cx + k * 7, cy + 19 - abs(k) * 1.5)], (67, 160, 71, 255), 0.8)
        z.linie([(cx - 19 + abs(k) * 1.5, cy + k * 7), (cx + 19 - abs(k) * 1.5, cy + k * 7)], (67, 160, 71, 255), 0.8)


for _n, _fz in (("amsel", _amsel), ("spatz", _spatz), ("meise", _meise), ("vogelhaus", _vogelhaus),
                ("meisenknoedel", _meisenknoedel)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _klatschen(z, f, t):
    """Zwei Hände, die im Takt zusammenklatschen; beim Zusammentreffen kleine Striche und ein Stern."""
    ph = abs(math.sin(t * 5))
    auf = ph * 7
    _hand(z, 39 - auf, 60, -12 - ph * 15, 1, g=1.15)
    _hand(z, 61 + auf, 60, 12 + ph * 15, -1, g=1.15)
    if ph < 0.35:
        for a in (-60, -30, 0, 30, 60):
            r = math.radians(a - 90)
            z.linie([(50 + 18 * math.cos(r), 42 + 18 * math.sin(r)), (50 + 26 * math.cos(r), 42 + 26 * math.sin(r))],
                    (255, 179, 0, 255), 1.6)
        z.stern(50, 26, 5, (255, 214, 64, 255))



for _n, _fz in (("klatschen", _klatschen),):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _schlittschuh(z, f, t):
    """Weißer Schlittschuh mit Kufe, der übers Eis gleitet."""
    dx = math.sin(t * 2) * 6
    z.ell(50, 86, 40, 5, (227, 242, 253, 255), outline=None)
    z.poly([(30 + dx, 24), (52 + dx, 24), (54 + dx, 52), (78 + dx, 58), (80 + dx, 70), (28 + dx, 70)], WEISS)
    z.rrect(28 + dx, 66, 80 + dx, 72, 2, (144, 164, 174, 255))
    for k in range(4):
        z.linie([(36 + dx, 30 + k * 7), (48 + dx, 30 + k * 7)], (229, 57, 53, 255), 1.0)
    z.linie([(26 + dx, 78), (84 + dx, 78), (88 + dx, 74)], (120, 144, 156, 255), 2.4)
    for x in (34, 74):
        z.linie([(x + dx, 72), (x + dx, 78)], (120, 144, 156, 255), 1.6)
    for k in range(3):
        z.linie([(14 + dx - k * 4, 74 + k * 3), (22 + dx - k * 4, 74 + k * 3)], (144, 202, 249, 255), 1.0)


def _pinguin(z, f, t):
    """Kleiner Pinguin, der watschelt (wackelt hin und her)."""
    w = math.sin(t * 6) * 8
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 86
        return (50 + x * c - y * si, 86 + x * si + y * c)
    schwarz, orange = (45, 52, 64, 255), (255, 152, 0, 255)
    for x in (42, 58):
        z.ell(*R(x, 86), 7, 3, orange)
    z.ell(*R(50, 58), 22, 28, schwarz)
    z.ell(*R(50, 64), 15, 21, WEISS, outline=None)
    for sx in (-1, 1):
        z.ell(*R(50 + sx * 22, 62), 5, 14, schwarz, winkel=w + sx * 20)
    for x in (43, 57):
        z.ell(*R(x, 44), 3.6, 4, WEISS)
        z.ell(*R(x, 44.5), 1.8, 2.2, LINIE, outline=None)
    z.poly([R(46, 50), R(54, 50), R(50, 56)], orange)


for _n, _fz in (("schlittschuh", _schlittschuh), ("pinguin", _pinguin)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _schaufel(z, f, t):
    """Rote Kinderschaufel mit Schnee, die auf und ab schaufelt."""
    w = -30 + math.sin(t * 4) * 12
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 50
        return (50 + x * c - y * si, 50 + x * si + y * c)
    z.ell(50, 86, 38, 6, (227, 242, 253, 255), outline=None)
    z.linie([R(50, 12), R(50, 58)], (141, 110, 99, 255), 3.0)
    z.poly([R(44, 10), R(56, 10), R(56, 15), R(44, 15)], (229, 57, 53, 255))
    z.poly([R(36, 56), R(64, 56), R(66, 80), R(50, 88), R(34, 80)], (229, 57, 53, 255))
    z.ell(*R(50, 70), 11, 6, WEISS, outline=None)


def _schneeburg(z, f, t):
    """Kleine Burg aus Schneeblöcken mit Tor und einem bunten Fähnchen, das flattert."""
    eis, rand = (236, 244, 252, 255), (144, 180, 210, 255)
    z.ell(50, 86, 44, 7, (227, 242, 253, 255), outline=None)
    z.rrect(20, 44, 80, 86, 2, eis, outline=rand)
    for x in (20, 34, 48, 62):
        z.rrect(x, 36, x + 9, 46, 1.5, eis, outline=rand)
    for y in (58, 72):
        z.linie([(20, y), (80, y)], rand, 0.8)
    z.ell(50, 86, 9, 14, (96, 125, 139, 255), outline=rand)
    z.linie([(66, 36), (66, 14)], (109, 76, 65, 255), 1.4)
    fl = math.sin(t * 6) * 3
    z.poly([(66, 14), (82, 18 + fl), (66, 24)], (229, 57, 53, 255), outline=None)
    for k in range(3):
        a = t * 3 + k * 2
        z.stern(14 + k * 34, 22 + 3 * math.sin(a), 2.5, (144, 202, 249, 255))


for _n, _fz in (("schaufel", _schaufel), ("schneeburg", _schneeburg)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _gefuehl_gesicht(z, t, art):
    """Rundes Gesicht mit einem Gefühl: froh, traurig, wuetend, muede."""
    farbe = {"froh": (255, 213, 79, 255), "traurig": (144, 202, 249, 255),
             "wuetend": (239, 83, 80, 255), "muede": (179, 157, 219, 255)}[art]
    dy = math.sin(t * 3) * 1.5 if art == "froh" else 0
    z.ell(50, 52 + dy, 34, 34, farbe)
    if art == "froh":
        for x in (38, 62):
            z.linie([(x - 6, 44 + dy), (x, 38 + dy), (x + 6, 44 + dy)], LINIE, 2.0)
        z.poly([(32, 58 + dy), (68, 58 + dy), (60, 72 + dy), (40, 72 + dy)], (183, 28, 28, 255))
        z.ell(50, 69 + dy, 7, 3, (240, 98, 146, 255), outline=None)
        for x in (28, 72):
            z.ell(x, 58 + dy, 5, 3, (255, 138, 128, 255), outline=None)
    elif art == "traurig":
        for x in (38, 62):
            z.ell(x, 46, 3.5, 4.5, LINIE, outline=None)
            innen = 1 if x < 50 else -1
            z.linie([(x - 7 * innen, 39), (x + 7 * innen, 33)], LINIE, 1.5)
        z.linie([(38, 72), (44, 66), (56, 66), (62, 72)], LINIE, 2.0)
        tr = (t * 0.8) % 1.0
        z.ell(36, 54 + tr * 14, 2.5, 3.5, (30, 136, 229, 255), outline=None)
    elif art == "wuetend":
        for x in (38, 62):
            z.ell(x, 48, 3.5, 4, LINIE, outline=None)
        z.linie([(30, 36), (44, 42)], LINIE, 2.2)
        z.linie([(70, 36), (56, 42)], LINIE, 2.2)
        z.linie([(38, 70), (62, 70)], LINIE, 2.2)
        dampf = (t * 1.2) % 1.0
        for x in (18, 82):
            z.ell(x, 30 - dampf * 10, 4 + dampf * 3, 3 + dampf * 2, (238, 238, 238, int(220 * (1 - dampf))), outline=None)
    else:  # muede
        for x in (38, 62):
            z.linie([(x - 7, 46), (x, 49), (x + 7, 46)], LINIE, 2.0)
        offen = 4 + 4 * abs(math.sin(t * 1.2))
        z.ell(50, 68, 6, offen, (121, 85, 72, 255))
        ph = (t * 0.6) % 1.0
        g = schrift(int(9 * (0.6 + ph * 0.7) * z.u))
        z.d.text(z.P(76 + ph * 8, 26 - ph * 14), "z", font=g, fill=(255, 255, 255, int(255 * (1 - ph))), anchor="mm",
                 stroke_width=max(1, int(0.6 * z.u)), stroke_fill=(57, 73, 171, int(255 * (1 - ph))))


for _art in ("froh", "traurig", "wuetend", "muede"):
    ZEICHNER["gefuehl_" + _art] = (lambda a: (lambda z, f, t: _gefuehl_gesicht(z, t, a)))(_art)
    ANIMIERT.add("gefuehl_" + _art)


def _regenschirm(z, f, t):
    """Bunter Regenschirm im Regen; Tropfen perlen ab."""
    w = math.sin(t * 2) * 5
    pts = [(50 + 38 * math.cos(math.radians(180 + a)), 46 + 30 * math.sin(math.radians(180 + a))) for a in range(0, 181, 10)]
    z.poly(pts + [(88, 46), (12, 46)], (229, 57, 53, 255))
    for k, x in enumerate((25, 50, 75)):
        z.poly([(x - 12.5, 46), (x, 18 if k == 1 else 24), (x + 12.5, 46)], (255, 202, 40, 255) if k % 2 == 0 else (30, 136, 229, 255), outline=None)
    z.linie([(50, 46), (50 + w * 0.3, 80)], (93, 64, 55, 255), 2.0)
    z.linie([(50 + w * 0.3, 80), (44 + w * 0.3, 86), (38 + w * 0.3, 80)], (93, 64, 55, 255), 2.0)
    rng = random.Random(5)
    for k in range(8):
        x = rng.uniform(8, 92)
        y = (rng.uniform(0, 100) + t * 60) % 100
        if y < 16 or (abs(x - 50) > 40 and y < 90) or y > 50:
            z.ell(x, y, 1.2, 2.6, (100, 181, 246, 255), outline=None)


ZEICHNER["regenschirm"] = _regenschirm
ANIMIERT.add("regenschirm")


def _finger_hand(z, t, n, zahl=True):
    """Kinderhand, die n Finger zeigt (1 = Daumen, 2 = + Zeigefinger … 5 = alle); winkt leicht."""
    w = math.sin(t * 4) * 6
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 50, y - 80
        return (50 + x * c - y * si, 80 + x * si + y * c)

    def fl(fx, fy, rx, ry, ww):
        z.poly([R(x, y) for x, y in ellipse_poly(fx, fy, rx, ry, ww)], HAUT, outline=HAUT_LINIE)
    lang = [(39, 34, 5.5, 15, -8), (51, 30, 5.5, 17, 0), (63, 34, 5.5, 15, 8), (73, 42, 5, 12, 18)]
    for i, (fx, fy, rx, ry, ww) in enumerate(lang):
        if i + 2 <= n:
            fl(fx, fy, rx, ry, ww)
    fl(54, 64, 22, 19, 0)
    for i, (fx, fy, rx, ry, ww) in enumerate(lang):
        if i + 2 > n:  # eingeklappter Finger: Knöchel oben auf der Handfläche
            fl(fx, 50, rx, 5, 0)
    if n >= 1:
        fl(28, 58, 6, 13, -55)
    if not zahl:  # Variante ohne Zahl (z. B. für Zähl-Rätsel, damit das Schattenbild nichts verrät)
        return
    g = schrift(int(14 * z.u))
    z.d.text(z.P(22, 24), str(n), font=g, fill=(255, 255, 255, 255), anchor="mm",
             stroke_width=max(1, int(1.0 * z.u)), stroke_fill=(94, 53, 177, 255))


for _k in range(1, 6):
    ZEICHNER["finger%d" % _k] = (lambda k: (lambda z, f, t: _finger_hand(z, t, k)))(_k)
    ANIMIERT.add("finger%d" % _k)
    ZEICHNER["hand%d" % _k] = (lambda k: (lambda z, f, t: _finger_hand(z, t, k, zahl=False)))(_k)
    ANIMIERT.add("hand%d" % _k)


def _wasser_flaeche(z, t, y=62):
    pts = [(0, 100)]
    for i in range(41):
        x = i * 2.5
        pts.append((x, y + 2 * math.sin(x * 0.2 + t * 3)))
    pts.append((100, 100))
    z.poly(pts, (129, 212, 250, 255), outline=None)


def _entchen_see(z, f, t):
    """Drei kleine Entchen schwimmen hintereinander auf dem See."""
    _wasser_flaeche(z, t)
    gelb, rand = (255, 214, 0, 255), (230, 160, 0, 255)
    for k, (x, s) in enumerate(((26, 1.0), (52, 0.85), (74, 0.75))):
        dy = math.sin(t * 3 + k) * 1.5
        y = 58 + dy
        z.ell(x, y, 12 * s, 7 * s, gelb, outline=rand)
        z.poly([(x + 10 * s, y - 2 * s), (x + 16 * s, y - 8 * s), (x + 14 * s, y + 1 * s)], gelb, outline=rand)
        z.ell(x - 8 * s, y - 9 * s, 6.5 * s, 6 * s, gelb, outline=rand)
        z.poly([(x - 14 * s, y - 10 * s), (x - 19 * s, y - 8 * s), (x - 14 * s, y - 6 * s)], (255, 112, 67, 255), outline=None)
        z.ell(x - 10 * s, y - 11 * s, 1.2 * s, 1.4 * s, LINIE, outline=None)


def _entchen_kopfueber(z, f, t):
    """Entchen gründelt: Köpfchen im Wasser, Schwänzchen in die Höh – wackelt mit dem Schwanz."""
    gelb, rand = (255, 214, 0, 255), (230, 160, 0, 255)
    w = math.sin(t * 6) * 8
    z.ell(50, 54, 15, 19, gelb, outline=rand, winkel=10)
    z.poly([(48, 36), (54 + w * 0.3, 18), (58, 38)], gelb, outline=rand)
    for x in (44, 56):
        z.linie([(x, 42), (x - 2 + w * 0.2, 30)], (255, 112, 67, 255), 1.6)
        z.ell(x - 2 + w * 0.2, 29, 3.5, 2, (255, 112, 67, 255), outline=None)
    _wasser_flaeche(z, t, 64)
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1.0
        z.ell(30 + k * 20, 78 - ph * 10, 2 + ph, 2 + ph, (225, 245, 254, int(230 * (1 - ph))), outline=None)


for _n, _fz in (("entchen_see", _entchen_see), ("entchen_kopfueber", _entchen_kopfueber)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _schnecke(z, f, t):
    """Langsame Schnecke mit Spiralhaus, die ganz gemächlich kriecht."""
    dx = (t * 2) % 8 - 4
    z.ell(50, 84, 40, 4, (200, 230, 201, 255), outline=None)
    koerper = (255, 204, 128, 255)
    z.poly([(18 + dx, 80), (82 + dx, 80), (84 + dx, 72), (30 + dx, 70), (22 + dx, 58), (14 + dx, 62)], koerper)
    for x, dy in ((16, -14), (24, -16)):
        z.linie([(x + 4 + dx, 60), (x + dx, 60 + dy)], (230, 160, 80, 255), 1.4)
        z.ell(x + dx, 60 + dy, 2.2, 2.2, (93, 64, 55, 255), outline=None)
    z.ell(20 + dx, 64, 1.6, 1.6, LINIE, outline=None)
    z.ell(56 + dx, 54, 22, 20, (161, 136, 127, 255))
    pts = []
    for i in range(60):
        a = i * 0.32
        r = 18 - i * 0.28
        pts.append((56 + dx + r * math.cos(a), 54 + r * math.sin(a)))
    z.linie(pts, (109, 76, 65, 255), 1.4)


ZEICHNER["schnecke"] = _schnecke
ANIMIERT.add("schnecke")


def _tomate(z, f, t):
    """Runde rote Tomate mit grünem Stielansatz, glänzt."""
    dy = math.sin(t * 2.5) * 1.5
    z.ell(50, 56 + dy, 30, 26, (229, 57, 53, 255))
    z.ell(38, 46 + dy, 6, 4, (255, 255, 255, 170), outline=None, winkel=-30)
    for a in range(0, 360, 72):
        r = math.radians(a - 90)
        z.ell(50 + 7 * math.cos(r), 32 + dy + 4 * math.sin(r), 6, 2.5, (67, 160, 71, 255), winkel=a - 90)
    z.linie([(50, 32 + dy), (52, 24 + dy)], (46, 125, 50, 255), 2.0)


def _gurke(z, f, t):
    """Lange grüne Gurke mit Pünktchen und eine Scheibe daneben."""
    w = math.sin(t * 2) * 4 - 20
    c, si = math.cos(math.radians(w)), math.sin(math.radians(w))

    def R(x, y):
        x, y = x - 46, y - 50
        return (46 + x * c - y * si, 50 + x * si + y * c)
    z.poly([R(x, y) for x, y in ellipse_poly(46, 50, 32, 11, 0)], (56, 142, 60, 255), outline=LINIE)
    for k in range(7):
        x, y = R(24 + k * 7, 47 + (k % 2) * 6)
        z.ell(x, y, 1.1, 1.1, (165, 214, 167, 255), outline=None)
    z.ell(76, 76, 11, 11, (56, 142, 60, 255))
    z.ell(76, 76, 9, 9, (220, 237, 200, 255), outline=None)
    for a in range(0, 360, 60):
        r = math.radians(a)
        z.ell(76 + 4 * math.cos(r), 76 + 4 * math.sin(r), 1, 1.4, (174, 213, 129, 255), outline=None)


def _brokkoli(z, f, t):
    """Brokkoli wie ein kleiner grüner Baum."""
    dy = math.sin(t * 2.5) * 1.5
    z.poly([(42, 86), (58, 86), (56, 56 + dy), (44, 56 + dy)], (156, 204, 101, 255))
    for x, y, r in ((50, 36, 14), (34, 46, 12), (66, 46, 12), (42, 52, 11), (58, 52, 11), (50, 24, 9)):
        z.ell(x, y + dy, r, r, (46, 125, 50, 255))
    rng = random.Random(3)
    for _ in range(18):
        z.ell(rng.uniform(26, 74), rng.uniform(22, 58) + dy, 1.6, 1.6, (102, 187, 106, 255), outline=None)


for _n, _fz in (("tomate", _tomate), ("gurke", _gurke), ("brokkoli", _brokkoli)):
    ZEICHNER[_n] = _fz
    ANIMIERT.add(_n)


def _engel(z, f, t):
    """Freundlicher Weihnachtsengel mit Heiligenschein und sanft schlagenden Flügeln."""
    schlag = 3 * math.sin(t * 3)
    gold = (255, 213, 79, 255)
    for sx in (-1, 1):
        z.ell(50 + sx * 22, 52 - schlag * 0.4, 15, 22 + schlag, (255, 255, 255, 255),
              outline=(144, 202, 249, 255), winkel=sx * 25)
    z.poly([(50, 42), (30, 88), (70, 88)], (255, 249, 196, 255), outline=(249, 168, 37, 255))
    z.ell(50, 88, 20, 3, (255, 249, 196, 255), outline=(249, 168, 37, 255))
    z.ell(50, 30, 13, 13, (255, 224, 178, 255))
    z.ell(50, 21, 13, 6, (255, 202, 40, 255), outline=None)
    _gesicht(z, 50, 30, 0.75)
    z.ell(50, 12, 11, 3, (0, 0, 0, 0), outline=gold)
    z.ell(50, 64, 3, 3, gold, outline=None)


ZEICHNER.update({"engel": _engel})
HINTERGRUND.update({"engel": (232, 234, 246, 255)})


def _roboter(z, f, t):
    """Freundlicher Spielzeug-Roboter, der eckig mit den Armen winkt; Antennenlicht blinkt."""
    metall = (144, 164, 174, 255)
    dunkel = (84, 110, 122, 255)
    arm = 8 * math.sin(t * 4)
    for sx in (-1, 1):
        a = arm * sx
        z.rrect(50 + sx * 26 - 5, 50 - a, 50 + sx * 26 + 5, 72 - a, 2, dunkel)
        z.ell(50 + sx * 26, 74 - a, 5, 4, metall)
    z.rrect(30, 46, 70, 80, 4, metall)
    z.rrect(38, 54, 62, 70, 2, (236, 239, 241, 255))
    for k, c in enumerate([(229, 57, 53, 255), (253, 216, 53, 255), (67, 160, 71, 255)]):
        z.ell(43 + k * 7, 62, 2.6, 2.6, c, outline=None)
    for sx in (-1, 1):
        z.rrect(50 + sx * 10 - 4, 80, 50 + sx * 10 + 4, 90, 1, dunkel)
    z.rrect(34, 16, 66, 44, 5, metall)
    z.linie([(50, 16), (50, 8)], LINIE, 1)
    an = 0.5 + 0.5 * math.sin(t * 6)
    z.ell(50, 7, 3.5, 3.5, mischen((255, 205, 210, 255), (229, 57, 53, 255), an))
    for sx in (-1, 1):
        z.ell(50 + sx * 7, 28, 4, 4, (255, 255, 255, 255))
        z.ell(50 + sx * 7, 28.5, 2, 2, (33, 150, 243, 255), outline=None)
    z.rrect(42, 36, 58, 40, 1, (255, 255, 255, 255))
    for k in range(1, 4):
        z.linie([(42 + k * 4, 36), (42 + k * 4, 40)], LINIE, 1)


ZEICHNER.update({"roboter": _roboter})
HINTERGRUND.update({"roboter": (224, 242, 241, 255)})


def _seifenblasen(z, f, t):
    """Pusteröhrchen mit Ring, aus dem große, bunt schillernde Seifenblasen aufsteigen."""
    z.linie([(22, 90), (34, 66)], (255, 112, 67, 255), 3)
    z.ell(36, 62, 6, 6, (0, 0, 0, 0), outline=(255, 112, 67, 255), breite=3)
    rng = random.Random(7)
    schimmer = [(244, 143, 177), (129, 212, 250), (255, 241, 118), (165, 214, 167)]
    for k in range(5):
        r = rng.uniform(7, 13)
        ph = (t * rng.uniform(0.15, 0.3) + k / 5) % 1
        x = 44 + ph * 30 + (k % 3 - 1) * 14 + math.sin(t * 2 + k) * 4
        y = 60 - ph * 46
        c = schimmer[k % 4]
        rand = tuple(int(v * 0.8) for v in c) + (255,)
        z.ell(x, y, r, r, c + (95,), outline=rand, breite=2)
        z.ell(x - r * 0.35, y - r * 0.4, r * 0.28, r * 0.18, (255, 255, 255, 235), outline=None, winkel=-30)


ZEICHNER.update({"seifenblasen": _seifenblasen})
ANIMIERT.add("seifenblasen")
HINTERGRUND.update({"seifenblasen": (232, 245, 253, 255)})


def _pferd(z, f, t):
    """Steckenpferd mit Mähne, das fröhlich auf und ab hüpft."""
    dy = -abs(math.sin(t * 5)) * 5
    braun, dunkel = (161, 110, 70, 255), (109, 76, 65, 255)
    z.linie([(40, 92 + dy), (56, 46 + dy)], (141, 85, 60, 255), 4)
    z.ell(38, 92 + dy, 6, 3, (229, 57, 53, 255))
    z.poly([(50, 50 + dy), (54, 26 + dy), (66, 18 + dy), (82, 30 + dy), (84, 42 + dy), (74, 46 + dy),
            (66, 40 + dy), (62, 54 + dy)], braun, outline=dunkel)
    for k in range(5):
        z.ell(52 - k * 1.5 + 2, 26 + k * 6 + dy, 5, 4, (255, 202, 40, 255), outline=(230, 160, 0, 255))
    z.poly([(60, 22 + dy), (62, 12 + dy), (66, 19 + dy)], braun, outline=dunkel)
    z.ell(70, 28 + dy, 2.4, 2.8, LINIE, outline=None)
    z.ell(81, 40 + dy, 1.4, 1.4, LINIE, outline=None)
    z.linie([(58, 44 + dy), (78, 36 + dy)], (229, 57, 53, 255), 2)
    z.ell(66, 34 + dy, 2, 1.4, (255, 140, 160, 150), outline=None)


ZEICHNER.update({"pferd": _pferd})
ANIMIERT.add("pferd")
HINTERGRUND.update({"pferd": (255, 243, 224, 255)})


def _koerper_gesicht(z, t, teil=None):
    """Kindergesicht; teil (augen/ohren/nase/mund) wird mit einem pulsierenden gelben Ring hervorgehoben."""
    puls = 1 + 0.08 * math.sin(t * 5)
    haar = (121, 85, 72, 255)
    for sx in (-1, 1):
        z.ell(50 + sx * 30, 54, 7, 10, HAUT, outline=HAUT_LINIE)
        z.ell(50 + sx * 30, 54, 3.5, 5.5, (230, 170, 140, 255), outline=None)
    z.ell(50, 52, 30, 32, HAUT, outline=HAUT_LINIE)
    z.ell(50, 28, 28, 12, haar, outline=None)
    z.poly([(24, 32), (30, 22), (40, 30)], haar, outline=None)
    for sx in (-1, 1):
        z.ell(50 + sx * 11, 48, 5, 6, (255, 255, 255, 255), outline=LINIE)
        z.ell(50 + sx * 11, 49, 2.6, 3.2, (66, 133, 244, 255), outline=None)
        z.ell(50 + sx * 11, 49, 1.2, 1.5, LINIE, outline=None)
        z.ell(50 + sx * 18, 62, 4, 2.4, (255, 140, 160, 140), outline=None)
    z.ell(50, 58, 3.5, 3, (230, 160, 130, 255), outline=HAUT_LINIE)
    z.d.arc([z.P(41, 62), z.P(59, 74)], 20, 160, fill=(200, 60, 80, 255), width=z.lw + 2)
    gelb = (255, 214, 0, 255)
    ringe = {"augen": [(39, 48, 8, 9), (61, 48, 8, 9)], "ohren": [(20, 54, 10, 13), (80, 54, 10, 13)],
             "nase": [(50, 58, 7, 7)], "mund": [(50, 69, 12, 7)]}
    for (x, y, rx, ry) in ringe.get(teil, []):
        z.d.ellipse([z.P(x - rx * puls, y - ry * puls), z.P(x + rx * puls, y + ry * puls)], outline=gelb,
                    width=int(1.6 * z.u))


ZEICHNER["gesicht_kind"] = lambda z, f, t: _koerper_gesicht(z, t)
for _teil in ("augen", "ohren", "nase", "mund"):
    ZEICHNER["gesicht_" + _teil] = (lambda teil: (lambda z, f, t: _koerper_gesicht(z, t, teil)))(_teil)
    ANIMIERT.add("gesicht_" + _teil)


def _torte(z, f, t):
    """Geburtstagstorte mit rosa Guss, Streuseln und fünf flackernden Kerzen."""
    z.ell(50, 86, 36, 5, (220, 220, 230, 255), outline=(170, 170, 190, 255))
    z.rrect(18, 58, 82, 84, 5, (255, 224, 178, 255), outline=(161, 110, 70, 255))
    z.rrect(18, 58, 82, 66, 4, (244, 143, 177, 255), outline=None)
    for k in range(7):
        x = 22 + k * 9.5
        z.ell(x, 66, 3.2, 3.5, (244, 143, 177, 255), outline=None)
    z.linie([(18, 74), (82, 74)], (240, 98, 146, 255), 2)
    rng = random.Random(3)
    for _ in range(14):
        z.ell(rng.uniform(24, 76), rng.uniform(59, 64), 1, 0.6,
              rng.choice([(255, 235, 59, 255), (66, 165, 245, 255), (102, 187, 106, 255), (255, 255, 255, 255)]),
              outline=None, winkel=rng.uniform(0, 180))
    farben = [(66, 165, 245, 255), (255, 202, 40, 255), (102, 187, 106, 255), (239, 83, 80, 255), (171, 71, 188, 255)]
    for k, x in enumerate((30, 40, 50, 60, 70)):
        z.rrect(x - 2, 40, x + 2, 58, 1, farben[k], outline=None)
        fl = 1 + 0.12 * math.sin(t * 15 + k * 1.7)
        z.ell(x, 35, 2.6 * fl, 4.4 * fl, (255, 167, 38, 255), outline=None)
        z.ell(x, 36, 1.3, 2.3, (255, 241, 118, 255), outline=None)


ZEICHNER.update({"torte": _torte})
ANIMIERT.add("torte")
HINTERGRUND.update({"torte": (255, 243, 224, 255)})


def _traktor(z, f, t):
    """Roter Traktor mit großem Hinterrad, Auspuffwölkchen und rollenden Rädern."""
    h = abs(math.sin(t * 6)) * 1.2
    rot, dunkel, grau = (229, 57, 53, 255), (66, 66, 66, 255), (189, 189, 189, 255)
    z.ell(50, 90, 38, 4, (0, 0, 0, 35), outline=None)
    z.rrect(56, 30 - h, 78, 56 - h, 3, (187, 222, 251, 255), outline=LINIE)
    z.rrect(54, 26 - h, 80, 31 - h, 2, rot, outline=LINIE)
    z.rrect(20, 50 - h, 80, 68 - h, 4, rot, outline=LINIE)
    z.rrect(22, 46 - h, 54, 52 - h, 2, rot, outline=LINIE)
    z.rrect(30, 30 - h, 34, 47 - h, 1, dunkel, outline=None)
    for k in range(3):
        z.ell(33 + k * 3, 24 - h - k * 5 - (t * 6 % 1) * 3, 3 + k, 2.5 + k * 0.6, (238, 238, 238, 200), outline=None)
    for k in range(3):
        z.linie([(24 + k * 6, 54 - h), (24 + k * 6, 62 - h)], (183, 28, 28, 255), 1.2)
    for cx, cy, r in ((68, 72, 17), (30, 78, 10)):
        z.ell(cx, cy, r, r, dunkel, outline=LINIE)
        z.ell(cx, cy, r * 0.55, r * 0.55, (255, 202, 40, 255), outline=None)
        for k in range(4):
            a = t * 4 + k * math.pi / 2
            z.linie([(cx, cy), (cx + math.cos(a) * r * 0.5, cy + math.sin(a) * r * 0.5)], (191, 144, 0, 255), 1.2)
        z.ell(cx, cy, r * 0.15, r * 0.15, grau, outline=None)


def _huhn(z, f, t):
    """Weißes Huhn mit rotem Kamm, das nach Körnern pickt."""
    p = max(0.0, math.sin(t * 4)) * 6
    weiss, rand = (255, 255, 255, 255), (141, 110, 99, 255)
    z.ell(50, 90, 26, 4, (0, 0, 0, 35), outline=None)
    for x in (44, 56):
        z.linie([(x, 76), (x, 88)], (255, 167, 38, 255), 2)
        z.linie([(x - 4, 89), (x + 4, 89)], (255, 167, 38, 255), 1.6)
    z.poly([(70, 50), (84, 36), (82, 56)], weiss, outline=rand)
    z.ell(54, 62, 22, 16, weiss, outline=rand)
    z.ell(58, 62, 10, 7, (245, 245, 245, 255), outline=rand, winkel=-15)
    kx, ky = 34, 42 + p
    z.ell(kx, ky, 11, 11, weiss, outline=rand)
    for dx in (-4, 0, 4):
        z.ell(kx + dx, ky - 11, 3, 4, (229, 57, 53, 255), outline=None)
    z.ell(kx - 6, ky + 7, 2.5, 4, (229, 57, 53, 255), outline=None)
    z.poly([(kx - 10, ky - 1), (kx - 19, ky + 2), (kx - 10, ky + 4)], (255, 167, 38, 255), outline=None)
    z.ell(kx - 3, ky - 3, 2, 2.3, LINIE, outline=None)
    z.ell(kx - 3.6, ky - 3.8, 0.7, 0.7, WEISS, outline=None)
    for k, x in enumerate((18, 24, 28)):
        z.ell(x, 86 + (k % 2), 1.4, 1, (255, 213, 79, 255), outline=None)


def _milch(z, f, t):
    """Milchflasche und volles Milchglas mit einem Tropfen."""
    weiss, rand = (255, 255, 255, 255), (144, 164, 174, 255)
    z.ell(50, 90, 32, 4, (0, 0, 0, 35), outline=None)
    z.rrect(22, 34, 48, 88, 6, (227, 242, 253, 255), outline=rand)
    z.rrect(24, 44, 46, 86, 5, weiss, outline=None)
    z.rrect(28, 20, 42, 36, 3, (227, 242, 253, 255), outline=rand)
    z.rrect(27, 14, 43, 21, 2, (30, 136, 229, 255), outline=LINIE)
    z.rrect(26, 56, 44, 70, 3, (30, 136, 229, 255), outline=None)
    z.ell(35, 63, 4, 3, weiss, outline=None)
    z.poly([(56, 50), (80, 50), (77, 88), (59, 88)], (227, 242, 253, 255), outline=rand)
    z.poly([(57, 56), (79, 56), (77, 86), (59, 86)], weiss, outline=None)
    z.ell(68, 56, 11, 2, (245, 245, 245, 255), outline=None)


def _brot(z, f, t):
    """Brotlaib mit Einschnitten und eine Scheibe Brot daneben."""
    kruste, innen, rand = (191, 120, 50, 255), (255, 236, 179, 255), (121, 72, 30, 255)
    z.ell(50, 88, 36, 4, (0, 0, 0, 35), outline=None)
    z.ell(42, 66, 28, 18, kruste, outline=rand)
    for k in range(3):
        x = 30 + k * 12
        z.linie([(x - 4, 58), (x + 4, 54)], rand, 1.6)
    z.rrect(66, 54, 86, 86, 8, kruste, outline=rand)
    z.rrect(69, 57, 83, 84, 6, innen, outline=None)
    rng = random.Random(7)
    for _ in range(6):
        z.ell(rng.uniform(71, 81), rng.uniform(60, 82), 0.9, 0.7, (240, 210, 150, 255), outline=None)


ZEICHNER.update({"traktor": _traktor, "huhn": _huhn, "milch": _milch, "brot": _brot})
ANIMIERT.update({"traktor", "huhn"})
HINTERGRUND.update({"traktor": (232, 245, 233, 255), "huhn": (255, 248, 225, 255),
                    "milch": (227, 242, 253, 255), "brot": (255, 243, 224, 255)})


def _luftballon(z, f, t):
    """Luftballon, der an seiner Schnur sanft schwebt und schaukelt (Farbe wählbar, sonst rot)."""
    farbe = (229, 57, 53, 255) if f is None else f
    dy = math.sin(t * 2) * 3
    dx = math.sin(t * 1.3) * 2
    cx, cy = 50 + dx, 38 + dy
    z.linie([(cx, cy + 27), (cx - 3, cy + 36), (cx + 2, cy + 44), (50, 90)], (120, 120, 120, 255), 1.1)
    z.ell(cx, cy, 20, 24, farbe)
    z.poly([(cx - 3, cy + 27), (cx + 3, cy + 27), (cx, cy + 23)], farbe)
    z.ell(cx - 8, cy - 10, 4.5, 8, (255, 255, 255, 140), outline=None, winkel=-25)


ZEICHNER.update({"luftballon": _luftballon})
ANIMIERT.add("luftballon")
HINTERGRUND.update({"luftballon": (227, 242, 253, 255)})


def _mauer(z, f, t):
    """Ziegelmauer mit roten Steinen und etwas Moos."""
    stein, fuge = (205, 92, 72, 255), (215, 204, 200, 255)
    z.ell(50, 90, 38, 4, (0, 0, 0, 35), outline=None)
    z.rrect(12, 40, 88, 88, 3, fuge, outline=LINIE)
    for r in range(4):
        y = 42 + r * 11.5
        off = 0 if r % 2 == 0 else -9
        x = 14 + off
        while x < 86:
            x0, x1 = max(14, x), min(86, x + 16)
            if x1 - x0 > 3:
                z.rrect(x0, y, x1, y + 9, 1.2, stein, outline=(150, 60, 45, 255))
            x += 18
    for x in (20, 46, 72):
        z.ell(x, 41, 6, 2.2, (124, 179, 66, 255), outline=None)


def _wanze(z, f, t):
    """Kleine, freundliche grüne Wanze, die tanzt (Beinchen wackeln)."""
    w = math.sin(t * 8)
    dy = abs(math.sin(t * 4)) * -3
    gruen, dunkel = (124, 179, 66, 255), (51, 105, 30, 255)
    z.ell(50, 90, 24, 4, (0, 0, 0, 35), outline=None)
    for k, y in enumerate((58, 66, 74)):
        s = w * (1 if k % 2 else -1) * 4
        z.linie([(34, y + dy), (22, y + 4 + s + dy), (18, y + 10 + s + dy)], LINIE, 1.6)
        z.linie([(66, y + dy), (78, y + 4 - s + dy), (82, y + 10 - s + dy)], LINIE, 1.6)
    z.poly([(30, 50 + dy), (70, 50 + dy), (66, 74 + dy), (50, 86 + dy), (34, 74 + dy)], gruen)
    z.linie([(50, 56 + dy), (50, 84 + dy)], dunkel, 1.2)
    z.poly([(40, 50 + dy), (60, 50 + dy), (50, 64 + dy)], (156, 204, 101, 255), outline=None)
    z.linie([(44, 34 + dy), (38, 22 + dy + w * 2)], LINIE, 1.4)
    z.linie([(56, 34 + dy), (62, 22 + dy - w * 2)], LINIE, 1.4)
    z.ell(38, 22 + dy + w * 2, 2, 2, dunkel, outline=None)
    z.ell(62, 22 + dy - w * 2, 2, 2, dunkel, outline=None)
    z.ell(50, 42 + dy, 13, 10, gruen)
    for sx in (-1, 1):
        z.ell(50 + sx * 5, 40 + dy, 3.2, 3.6, WEISS, outline=None)
        z.ell(50 + sx * 5, 41 + dy, 1.8, 2.2, LINIE, outline=None)
    z.d.arc([z.P(45, 42 + dy), z.P(55, 49 + dy)], 20, 160, fill=LINIE, width=z.lw)


ZEICHNER.update({"mauer": _mauer, "wanze": _wanze})
ANIMIERT.add("wanze")
HINTERGRUND.update({"mauer": (227, 242, 253, 255), "wanze": (241, 248, 233, 255)})


def _taschentuch(z, f, t):
    """Taschentuchbox mit einem herausschauenden Tuch, das leicht flattert."""
    w = math.sin(t * 3) * 2
    z.ell(50, 90, 32, 4, (0, 0, 0, 35), outline=None)
    z.rrect(20, 56, 80, 86, 4, (129, 212, 250, 255))
    z.ell(50, 60, 12, 3.5, (2, 119, 189, 255), outline=None)
    for k, x in enumerate((30, 45, 60, 72)):
        z.ell(x, 74, 3, 3, (255, 255, 255, 200), outline=None)
    z.poly([(42, 60), (58, 60), (64 + w, 34), (50, 26 + w), (36 - w, 34)], WEISS)
    z.linie([(46, 40), (54, 38)], (200, 200, 200, 255), 1)


def _wasserglas(z, f, t):
    """Glas Wasser mit Blasen, die aufsteigen."""
    z.ell(50, 90, 24, 4, (0, 0, 0, 35), outline=None)
    z.poly([(30, 26), (70, 26), (65, 88), (35, 88)], (236, 239, 241, 255))
    z.poly([(32, 40), (68, 40), (64, 86), (36, 86)], (129, 212, 250, 255), outline=None)
    z.ell(50, 40, 18, 2.5, (179, 229, 252, 255), outline=None)
    for k in range(4):
        y = 84 - ((t * 0.7 + k * 0.25) % 1) * 40
        z.ell(42 + k * 5, y, 1.6, 1.6, (255, 255, 255, 220), outline=None)
    z.linie([(34, 30), (38, 82)], (255, 255, 255, 180), 2)


ZEICHNER.update({"taschentuch": _taschentuch, "wasserglas": _wasserglas})
ANIMIERT.update({"taschentuch", "wasserglas"})
HINTERGRUND.update({"taschentuch": (227, 242, 253, 255), "wasserglas": (232, 245, 233, 255)})
