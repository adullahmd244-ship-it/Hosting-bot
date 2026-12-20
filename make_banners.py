"""ব্যানার ছবি বানায় (assets/*.png)। ব্র্যান্ড/ওনার বদলাতে নিচের কনস্ট্যান্ট এডিট করে চালাও:  python make_banners.py
প্রয়োজন: pip install pillow numpy"""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BRAND = "KAWSAR AUTO HOST"
OWNER = "@TC_BRAND_LEADER"
VERSION = "v2.0"
W, H = 1280, 600
OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)

FONT_BLACK = ["/usr/share/fonts/opentype/inter/Inter-Black.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
FONT_MED = ["/usr/share/fonts/opentype/inter/Inter-Medium.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]


def font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


# name: (title, subtitle, bg1, bg2, accent)
BANNERS = {
    "welcome": (BRAND.split()[0] + " HOST", "UPLOAD  •  RUN  •  24/7", (8, 18, 48), (22, 62, 140), (60, 140, 255)),
    "bots":    ("YOUR BOTS", "MANAGE  &  DEPLOY", (6, 30, 38), (10, 96, 100), (40, 220, 190)),
    "control": ("BOT CONTROL", "START  •  STOP  •  LOGS", (28, 12, 10), (120, 52, 18), (255, 140, 40)),
    "owner":   ("OWNER", OWNER, (22, 16, 8), (110, 82, 20), (255, 200, 60)),
    "confirm": ("CONFIRM", "THIS CANNOT BE UNDONE", (36, 8, 16), (130, 24, 50), (255, 70, 90)),
    "profile": ("PROFILE", "YOUR ACCOUNT", (22, 10, 44), (86, 40, 150), (180, 110, 255)),
    "help":    ("HELP", "HOW TO HOST YOUR BOT", (8, 30, 18), (20, 110, 60), (90, 230, 130)),
    "upload":  ("UPLOAD", "SEND YOUR  .ZIP  FILE", (8, 22, 44), (14, 90, 150), (70, 200, 255)),
    "admin":   ("ADMIN PANEL", "USERS  •  BOTS  •  BAN", (20, 14, 30), (80, 30, 90), (255, 90, 200)),
}


def spaced(draw, xy, text, fnt, fill, spacing, anchor="center"):
    widths = [draw.textlength(c, font=fnt) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor == "center":
        x -= total / 2
    for c, w in zip(text, widths):
        draw.text((x, y), c, font=fnt, fill=fill)
        x += w + spacing
    return total


def make(name, title, sub, c1, c2, acc):
    yy, xx = np.mgrid[0:H, 0:W]
    t = (xx / W * 0.5 + yy / H * 0.5)[..., None]
    dark = np.array((8, 10, 20))
    img = (dark * (1 - t) + np.array(c1) * 1.3 * t).clip(0, 255).astype(np.uint8)
    base = Image.fromarray(img, "RGB").convert("RGBA")

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((-250, H * 0.55, 450, H * 1.5), fill=c2 + (200,))
    gd.ellipse((W * 0.65, -300, W * 1.2, H * 0.55), fill=acc + (110,))
    base = Image.alpha_composite(base, glow.filter(ImageFilter.GaussianBlur(130))).convert("RGB")  # RGB হলে স্বচ্ছ রঙ ঠিকমতো মেশে

    d = ImageDraw.Draw(base, "RGBA")
    for x in range(0, W, 64):
        d.line((x, 0, x, H), fill=(255, 255, 255, 10))
    for y in range(0, H, 64):
        d.line((0, y, W, y), fill=(255, 255, 255, 10))
    d.rounded_rectangle((40, 40, W - 40, H - 40), 36, fill=(255, 255, 255, 12), outline=acc + (130,), width=3)
    for k, c in enumerate(((255, 95, 87), (254, 188, 46), (40, 200, 64))):
        d.ellipse((76 + k * 34, 76, 96 + k * 34, 96), fill=c)
    spaced(d, (200, 72), BRAND, font(FONT_MED, 26), (220, 228, 245, 220), 4, anchor="left")

    size = 130 if len(title) <= 9 else 100
    tf = font(FONT_BLACK, size)
    spaced(d, (W / 2, 205), title, tf, (255, 255, 255, 255), size * 0.05)
    sf = font(FONT_MED, 32)
    sw = sum(d.textlength(c, font=sf) for c in sub) + 6 * (len(sub) - 1)
    d.rounded_rectangle((W / 2 - sw / 2 - 40, 390, W / 2 + sw / 2 + 40, 460), 35, fill=acc + (45,), outline=acc + (255,), width=3)
    spaced(d, (W / 2, 406), sub, sf, (255, 255, 255, 240), 6)
    vf = font(FONT_MED, 24)
    d.text((W - 80 - d.textlength(VERSION, font=vf), H - 90), VERSION, font=vf, fill=(200, 210, 230, 200))
    base.convert("RGB").save(OUT / f"{name}.png", optimize=True)


if __name__ == "__main__":
    for n, (t, s, a, b, c) in BANNERS.items():
        make(n, t, s, a, b, c)
        print("ok", n)
