#!/usr/bin/env python3
"""
Four rotating visual templates for the Hellblazer recap Shorts.

Each template provides three frame builders — intro(), issue(), outro() —
that share the same geometry contract as the classic generator in shorts.py
(1080x1920, silent, the per-issue card reused as the hero image) but restyle
everything around the card. shorts.py picks a template per 5-block on a
rotation so consecutive Shorts never look the same.

  1  DOSSIER      cold charcoal, typewriter labels, red evidence stamps
  2  NEON OCCULT  magenta/cyan glow, a faint summoning sigil
  3  NEWSPRINT    cream tabloid, tall condensed headlines (light template)
  4  SMOKE & EMBER warm amber noir, drifting smoke

All four use only fonts committed under assets/fonts, so the GitHub Actions
runner renders them identically.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

import countdown as C

SW, SH = 1080, 1920

# repo fonts
ANTON, BOLD, SEMI, MED, ITAL = C.ANTON, C.BOLD, C.SEMI, C.MED, C.ITALIC
MONO, MONOB, COND = "IBMPlexMono-Regular.ttf", "IBMPlexMono-Bold.ttf", "BigShoulders-Bold.ttf"

# palette
WHITE, MUTED, BLUE, EMBER, GOLD = C.WHITE, C.MUTED, C.BLUE, C.EMBER, C.GOLD
MAGENTA = (255, 46, 138)
CYAN = (46, 221, 236)
PAPER = (227, 222, 208)
INK = (22, 23, 27)
RED = (196, 42, 40)
AMBER = (255, 158, 66)


def f(name, size):
    return C.font(name, size)


def save(img: Image.Image, path: Path) -> Path:
    img.convert("RGB").save(path, "JPEG", quality=94, subsampling=0)
    return path


def hero(card_path: Path, width: int) -> Image.Image:
    c = Image.open(card_path).convert("RGBA")
    return c.resize((width, round(c.height * width / c.width)), Image.LANCZOS)


def card_shadow(img, card, x, y, radius=26, alpha=175, dy=12):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", card.size, (0, 0, 0, alpha)), (x, y + dy))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(radius)))
    img.alpha_composite(card, (x, y))


def glow_mask(mask, color, radius, strength):
    m = mask.filter(ImageFilter.GaussianBlur(radius)).point(lambda v: int(min(255, v * strength)))
    g = Image.new("RGBA", mask.size, color + (0,))
    g.putalpha(m)
    return g


def ctext(d, cx, y, text, font, fill, anchor="mm"):
    d.text((cx, y), text, font=font, fill=fill, anchor=anchor)


# =========================================================================
# 1 — DOSSIER
# =========================================================================

_dossier_bg = None


def _bg_dossier():
    global _dossier_bg
    if _dossier_bg is not None:
        return _dossier_bg.copy()
    grad = Image.linear_gradient("L").resize((SW, SH))
    bg = ImageOps.colorize(grad, black=(13, 14, 17), white=(31, 34, 41)).convert("RGB")
    noise = Image.effect_noise((SW, SH), 20).convert("RGB")
    bg = Image.blend(bg, noise, 0.05).convert("RGBA")
    d = ImageDraw.Draw(bg)
    for gy in range(140, SH, 56):
        d.line((70, gy, SW - 70, gy), fill=(255, 255, 255, 7))
    vig = Image.radial_gradient("L").resize((SW, SH)).point(lambda v: int(max(0, v - 70) * 0.9))
    bg.paste((0, 0, 0), mask=vig)
    _dossier_bg = bg
    return bg.copy()


def _stamp(text, color=RED, size=40, angle=-9, border=5):
    fo = f(MONOB, size)
    pad = 16
    w = int(fo.getlength(text)) + pad * 2
    h = size + pad * 2
    s = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.rectangle((2, 2, w - 3, h - 3), outline=color + (255,), width=border)
    d.text((pad, h // 2 + 2), text, font=fo, fill=color + (255,), anchor="lm")
    # ink fade
    tex = Image.effect_noise((w, h), 60).point(lambda v: 255 if v > 90 else 180)
    s.putalpha(Image.composite(s.split()[3], Image.new("L", (w, h), 0), tex))
    return s.rotate(angle, expand=True, resample=Image.BICUBIC)


def _label_strip(text, fill=WHITE, bg=(0, 0, 0, 0)):
    fo = f(MONO, 28)
    return fo, text


def t1_intro(cfg, lo, hi, days, tmp):
    img = _bg_dossier()
    d = ImageDraw.Draw(img)
    C.badge(img, 70, 96, 92)
    d = ImageDraw.Draw(img)
    d.text((186, 128), "BATDAN FIELD UNIT", font=f(MONO, 26), fill=MUTED, anchor="lm")
    d.text((186, 162), "HELLBLAZER ARCHIVE", font=f(MONOB, 30), fill=BLUE, anchor="lm")
    # file header
    d.line((70, 240, SW - 70, 240), fill=(255, 255, 255, 40), width=2)
    ctext(d, SW / 2, 360, "CASE FILE", f(ANTON, 150), WHITE)
    d.text((SW / 2, 470), f"SUBJECT:  J. CONSTANTINE", font=f(MONO, 34), fill=MUTED, anchor="mm")
    d.text((SW / 2, 520), f"EXHIBITS:  #{lo}  —  #{hi}", font=f(MONOB, 40), fill=WHITE, anchor="mm")
    d.line((70, 600, SW - 70, 600), fill=(255, 255, 255, 40), width=2)
    # typed body
    d.text((110, 700), "FILE CONTAINS FIVE (5) ISSUES", font=f(MONO, 32), fill=MUTED, anchor="lm")
    d.text((110, 748), "PENDING REVIEW.", font=f(MONO, 32), fill=MUTED, anchor="lm")
    # days remaining block
    d.text((SW / 2, 960), "DAYS TO DECLASSIFY", font=f(MONO, 32), fill=BLUE, anchor="mm")
    ctext(d, SW / 2, 1140, str(days), f(ANTON, 300), WHITE)
    d.text((SW / 2, 1330), "UNTIL #1 TURNS 40", font=f(MONO, 32), fill=MUTED, anchor="mm")
    # stamp
    img.alpha_composite(_stamp("EVIDENCE", RED, 56, -11), (SW - 470, 1480))
    img.alpha_composite(_stamp("REVIEWED", BLUE, 40, 7), (140, 1560))
    return save(img, tmp / "00_intro.jpg")


def t1_issue(cfg, row, card_path, idx, total, tmp):
    img = _bg_dossier()
    d = ImageDraw.Draw(img)
    # typed header
    d.text((80, 110), f"EXHIBIT {idx} OF {total}", font=f(MONOB, 40), fill=WHITE, anchor="lm")
    d.text((80, 158), f"FILE REF // HB-{row['issue']:03d}", font=f(MONO, 28), fill=MUTED, anchor="lm")
    cd = C.cover_date(row["issue"]) if hasattr(C, "cover_date") else ""
    if cd:
        d.text((SW - 80, 130), cd.upper(), font=f(MONOB, 34), fill=BLUE, anchor="rm")
    # card, clipped like a photo
    cw = 900
    card = hero(card_path, cw)
    cx, cy = (SW - cw) // 2, 268
    img.alpha_composite(Image.new("RGBA", (cw + 28, card.height + 28), (233, 229, 214, 36)), (cx - 14, cy - 14))
    card_shadow(img, card, cx, cy)
    img.alpha_composite(_stamp(f"#{row['issue']:03d}", RED, 34, -8), (cx + cw - 150, cy - 24))
    d = ImageDraw.Draw(img)
    # ledger tally
    ly = cy + card.height + 60
    d.line((80, ly, SW - 80, ly), fill=(255, 255, 255, 46), width=2)
    d.text((80, ly + 48), "RUNNING LEDGER", font=f(MONO, 28), fill=MUTED, anchor="lm")
    d.text((80, ly + 118), "FRIENDS BURNED", font=f(MONO, 30), fill=MUTED, anchor="lm")
    d.text((SW - 80, ly + 118), f"{row['friends_total']:>3}", font=f(MONOB, 46), fill=EMBER, anchor="rm")
    d.text((80, ly + 180), "CIGARETTES", font=f(MONO, 30), fill=MUTED, anchor="lm")
    d.text((SW - 80, ly + 180), f"{row['cigs_total']:>3}", font=f(MONOB, 46), fill=WHITE, anchor="rm")
    d.line((80, ly + 224, SW - 80, ly + 224), fill=(255, 255, 255, 30), width=1)
    return save(img, tmp / f"{idx:02d}_issue{row['issue']:03d}.jpg")


def t1_outro(cfg, issues, days, tmp):
    total = cfg["total_issues"]
    hi = issues[-1]["issue"]
    img = _bg_dossier()
    d = ImageDraw.Draw(img)
    C.badge(img, SW // 2 - 80, 150, 160)
    d = ImageDraw.Draw(img)
    d.text((SW / 2, 380), "CASE STATUS", font=f(MONO, 34), fill=BLUE, anchor="mm")
    ctext(d, SW / 2, 490, f"{hi} CLOSED", f(ANTON, 128), WHITE)
    d.text((SW / 2, 586), f"{total - hi} FILES STILL OPEN", font=f(MONOB, 40), fill=MUTED, anchor="mm")
    d.line((110, 660, SW - 110, 660), fill=(255, 255, 255, 46), width=2)
    f_tot, c_tot = issues[-1]["friends_total"], issues[-1]["cigs_total"]
    d.text((140, 760), "FRIENDS BURNED", font=f(MONO, 34), fill=MUTED, anchor="lm")
    d.text((SW - 140, 760), f"{f_tot}", font=f(ANTON, 96), fill=EMBER, anchor="rm")
    d.text((140, 900), "CIGARETTES SMOKED", font=f(MONO, 34), fill=MUTED, anchor="lm")
    d.text((SW - 140, 900), f"{c_tot}", font=f(ANTON, 96), fill=WHITE, anchor="rm")
    d.line((110, 980, SW - 110, 980), fill=(255, 255, 255, 46), width=2)
    scored = [r for r in issues if r.get("score") is not None]
    if scored:
        best = max(scored, key=lambda r: r["score"])
        d.text((SW / 2, 1070), "FLAGGED EXHIBIT", font=f(MONO, 32), fill=MUTED, anchor="mm")
        C.draw_stars(img, int((SW - (5 * 56 + 4 * 12)) / 2), 1116, best["score"], size=56, gap=12)
        d = ImageDraw.Draw(img)
        d.text((SW / 2, 1240), f"#{best['issue']}   {best['score']:g}/5", font=f(MONOB, 48), fill=GOLD, anchor="mm")
    img.alpha_composite(_stamp("CONTINUED", RED, 46, -8), (SW - 470, 1360))
    d = ImageDraw.Draw(img)
    d.text((SW / 2, 1560), "DAILY COUNTDOWN", font=f(MONO, 30), fill=MUTED, anchor="mm")
    ctext(d, SW / 2, 1636, cfg["handle"], f(ANTON, 64), BLUE)
    d.text((SW / 2, 1716), "FULL REVIEWS ON YOUTUBE // BATDAN", font=f(MONO, 28), fill=MUTED, anchor="mm")
    return save(img, tmp / "99_outro.jpg")


# =========================================================================
# 2 — NEON OCCULT
# =========================================================================

def _sigil_mask(size):
    def paint(d, w, h):
        cx, cy, R = w / 2, h / 2, w * 0.45
        lw = int(w * 0.012)
        d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=(255, 255, 255, 255), width=lw)
        d.ellipse((cx - R * 0.84, cy - R * 0.84, cx + R * 0.84, cy + R * 0.84),
                  outline=(255, 255, 255, 255), width=int(lw * 0.6))
        pts = [(cx + R * 0.84 * math.cos(math.radians(-90 + i * 72)),
                cy + R * 0.84 * math.sin(math.radians(-90 + i * 72))) for i in range(5)]
        order = [0, 2, 4, 1, 3, 0]
        d.line([pts[o] for o in order], fill=(255, 255, 255, 255), width=lw, joint="curve")
    return C.shape_layer(size, size, paint).split()[3]


def _bg_neon(sigil=True):
    bg = Image.new("RGBA", (SW, SH), (8, 7, 13, 255))
    # faint radial core glow
    core = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(core).ellipse((SW / 2 - 430, 780, SW / 2 + 430, 1640), fill=120)
    bg.alpha_composite(glow_mask(core, (60, 20, 70), 160, 0.5))
    if sigil:
        m = _sigil_mask(760)
        full = Image.new("L", (SW, SH), 0)
        full.paste(m, (int(SW / 2 - 380), 820))
        bg.alpha_composite(glow_mask(full, MAGENTA, 30, 0.9))
        bg.alpha_composite(glow_mask(full, CYAN, 14, 0.7))
        line = Image.new("RGBA", (SW, SH), MAGENTA + (0,))
        line.putalpha(full.point(lambda v: int(v * 0.5)))
        bg.alpha_composite(line)
    vig = Image.radial_gradient("L").resize((SW, SH)).point(lambda v: int(max(0, v - 60) * 0.95))
    bg.paste((0, 0, 0), mask=vig)
    return bg


def _neon_text(img, cx, y, text, font, radius=26):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((cx, y), text, font=font, fill=255, anchor="mm")
    img.alpha_composite(glow_mask(mask, MAGENTA, radius, 1.0))
    img.alpha_composite(glow_mask(mask, CYAN, radius // 2, 0.9))
    ImageDraw.Draw(img).text((cx, y), text, font=font, fill=WHITE, anchor="mm")


def _neon_border(img, box, width=6, radius=20):
    line = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(line).rounded_rectangle(box, radius=radius, outline=(255, 255, 255, 255), width=width)
    mask = line.split()[3]
    img.alpha_composite(glow_mask(mask, MAGENTA, 24, 1.1))
    img.alpha_composite(glow_mask(mask, CYAN, 10, 1.2))
    img.alpha_composite(line)


def t2_intro(cfg, lo, hi, days, tmp):
    img = _bg_neon(sigil=True)
    C.badge(img, SW // 2 - 90, 250, 180)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 620, cfg["series"], f(ANTON, 96), WHITE, 6, "center")
    C.draw_tracked(d, SW / 2, 678, "40TH ANNIVERSARY COUNTDOWN", f(SEMI, 28), CYAN, 5, "center")
    _neon_text(img, SW / 2, 900, "THE NEXT FIVE", f(ANTON, 104))
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1010, f"ISSUES {lo}–{hi}  ·  SUMMONED", f(SEMI, 38), MAGENTA, 3, "center")
    _neon_text(img, SW / 2, 1360, str(days), f(ANTON, 240))
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1520, "DAYS TO GO", f(ANTON, 52), CYAN, 4, "center")
    C.draw_tracked(d, SW / 2, 1574, "UNTIL #1 TURNS 40", f(SEMI, 28), MUTED, 3, "center")
    return save(img, tmp / "00_intro.jpg")


def t2_issue(cfg, row, card_path, idx, total, tmp):
    img = _bg_neon(sigil=False)
    d = ImageDraw.Draw(img)
    C.badge(img, 56, 70, 92)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, 172, 116, cfg["series"], f(ANTON, 44), WHITE, 4)
    C.draw_tracked(d, 174, 150, f"CONJURING {idx} OF {total}", f(SEMI, 26), CYAN, 4)
    cw = 940
    card = hero(card_path, cw)
    cx, cy = (SW - cw) // 2, 262
    card_shadow(img, card, cx, cy, radius=28, alpha=150)
    _neon_border(img, (cx - 12, cy - 12, cx + cw + 12, cy + card.height + 12), width=6, radius=18)
    d = ImageDraw.Draw(img)
    fy = cy + card.height + 60
    C.draw_tracked(d, SW / 2, fy + 46, "RUNNING TALLY", f(SEMI, 28), MAGENTA, 6, "center")
    ny = fy + 150
    flame, cig = C.flame_icon(64), C.cigarette_icon(104, 64)
    img.alpha_composite(flame, (268, ny - 64))
    d = ImageDraw.Draw(img)
    d.text((348, ny), f"{row['friends_total']}", font=f(ANTON, 72), fill=WHITE, anchor="ls")
    img.alpha_composite(cig, (604, ny - 56))
    d = ImageDraw.Draw(img)
    d.text((724, ny), f"{row['cigs_total']}", font=f(ANTON, 72), fill=WHITE, anchor="ls")
    return save(img, tmp / f"{idx:02d}_issue{row['issue']:03d}.jpg")


def t2_outro(cfg, issues, days, tmp):
    total = cfg["total_issues"]
    hi = issues[-1]["issue"]
    img = _bg_neon(sigil=True)
    C.badge(img, SW // 2 - 80, 150, 160)
    _neon_text(img, SW / 2, 430, f"{hi} DOWN", f(ANTON, 118), radius=28)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 540, f"{total - hi} TO GO", f(BOLD, 52), CYAN, 4, "center")
    f_tot, c_tot = issues[-1]["friends_total"], issues[-1]["cigs_total"]
    C.draw_tracked(d, SW / 2, 700, "THE TALLY SO FAR", f(SEMI, 32), MAGENTA, 6, "center")

    def stat(base_y, icon, number, label):
        fo = f(ANTON, 118)
        s = str(number)
        nw = fo.getlength(s)
        gap = 30
        x0 = (SW - (icon.width + gap + nw)) / 2
        img.alpha_composite(icon, (int(x0), int(base_y - icon.height + 6)))
        dd = ImageDraw.Draw(img)
        dd.text((x0 + icon.width + gap, base_y), s, font=fo, fill=WHITE, anchor="ls")
        C.draw_tracked(dd, SW / 2, base_y + 48, label, f(SEMI, 30), CYAN, 3, "center")

    stat(846, C.flame_icon(92), f_tot, "FRIENDS BURNED")
    stat(1050, C.cigarette_icon(150, 92), c_tot, "CIGARETTES SMOKED")
    scored = [r for r in issues if r.get("score") is not None]
    if scored:
        best = max(scored, key=lambda r: r["score"])
        d = ImageDraw.Draw(img)
        C.draw_tracked(d, SW / 2, 1200, "PICK OF THE FIVE", f(SEMI, 32), MAGENTA, 6, "center")
        C.draw_stars(img, int((SW - (5 * 58 + 4 * 12)) / 2), 1244, best["score"], size=58, gap=12)
        d = ImageDraw.Draw(img)
        C.draw_tracked(d, SW / 2, 1382, f"#{best['issue']}   ·   {best['score']:g}/5", f(BOLD, 50), GOLD, 2, "center")
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1560, "DAILY COUNTDOWN", f(SEMI, 30), MUTED, 5, "center")
    _neon_text(img, SW / 2, 1636, cfg["handle"], f(ANTON, 60), radius=18)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1716, "FULL REVIEWS ON YOUTUBE · BATDAN", f(SEMI, 28), MUTED, 4, "center")
    return save(img, tmp / "99_outro.jpg")


# =========================================================================
# 3 — NEWSPRINT (light)
# =========================================================================

_news_bg = None


def _bg_news():
    global _news_bg
    if _news_bg is not None:
        return _news_bg.copy()
    bg = Image.new("RGB", (SW, SH), PAPER)
    noise = Image.effect_noise((SW, SH), 16).convert("RGB")
    bg = Image.blend(bg, noise, 0.06).convert("RGBA")
    # aged edges
    vig = Image.radial_gradient("L").resize((SW, SH)).point(lambda v: int(max(0, v - 110) * 0.45))
    bg.paste((150, 140, 116), mask=vig)
    _news_bg = bg
    return bg.copy()


def _masthead(img, y=70):
    d = ImageDraw.Draw(img)
    d.rectangle((60, y, SW - 60, y + 92), fill=INK)
    d.text((SW / 2, y + 46), "THE HELLBLAZER HERALD", font=f(COND, 62), fill=PAPER, anchor="mm")
    d.line((60, y + 108, SW - 60, y + 108), fill=INK, width=3)
    d.line((60, y + 116, SW - 60, y + 116), fill=INK, width=1)


def t3_intro(cfg, lo, hi, days, tmp):
    img = _bg_news()
    _masthead(img, 70)
    d = ImageDraw.Draw(img)
    d.text((SW / 2, 240), "COLLECTOR'S EDITION · BATDAN", font=f(MONO, 26), fill=INK, anchor="mm")
    # giant condensed headline
    d.text((SW / 2, 470), "FIVE MORE", font=f(COND, 210), fill=INK, anchor="mm")
    d.text((SW / 2, 650), "IN THE BAG", font=f(COND, 210), fill=INK, anchor="mm")
    d.line((80, 770, SW - 80, 770), fill=INK, width=3)
    d.text((SW / 2, 840), f"ISSUES {lo}–{hi} UNDER REVIEW", font=f(BOLD, 44), fill=INK, anchor="mm")
    d.line((80, 910, SW - 80, 910), fill=INK, width=1)
    # countdown box
    d.rectangle((150, 1040, SW - 150, 1560), outline=INK, width=4)
    d.text((SW / 2, 1120), "DAYS TO THE 40TH", font=f(BOLD, 40), fill=INK, anchor="mm")
    d.text((SW / 2, 1320), str(days), font=f(COND, 290), fill=INK, anchor="mm")
    d.text((SW / 2, 1500), "UNTIL #1 TURNS 40", font=f(MONO, 30), fill=INK, anchor="mm")
    d.text((SW / 2, 1660), "HELLBLAZER VOL. 1 · READING ALL 300", font=f(MONO, 28), fill=INK, anchor="mm")
    return save(img, tmp / "00_intro.jpg")


def t3_issue(cfg, row, card_path, idx, total, tmp):
    img = _bg_news()
    d = ImageDraw.Draw(img)
    d.rectangle((60, 60, SW - 60, 150), fill=INK)
    d.text((80, 105), f"EXHIBIT {idx}/{total}", font=f(COND, 54), fill=PAPER, anchor="lm")
    cd = C.cover_date(row["issue"]) if hasattr(C, "cover_date") else ""
    d.text((SW - 80, 105), (cd.upper() + "  ·  " if cd else "") + f"NO. {row['issue']}", font=f(MONO, 30), fill=PAPER, anchor="rm")
    # framed photo (white border on dark card reads as a pasted press photo)
    cw = 884
    card = hero(card_path, cw)
    cx, cy = (SW - cw) // 2, 232
    d.rectangle((cx - 16, cy - 16, cx + cw + 16, cy + card.height + 16), fill=(248, 246, 238))
    card_shadow(img, card, cx, cy, radius=22, alpha=90)
    d = ImageDraw.Draw(img)
    # stat boxes
    by = cy + card.height + 56
    d.line((60, by, SW - 60, by), fill=INK, width=3)
    d.text((80, by + 54), "THE RUNNING TALLY", font=f(COND, 50), fill=INK, anchor="lm")
    bw = (SW - 120 - 30) // 2
    for i, (lab, val, col) in enumerate([("FRIENDS BURNED", row["friends_total"], EMBER),
                                         ("CIGS SMOKED", row["cigs_total"], INK)]):
        bx = 60 + i * (bw + 30)
        d.rectangle((bx, by + 96, bx + bw, by + 250), outline=INK, width=3)
        d.text((bx + bw / 2, by + 170), str(val), font=f(COND, 110), fill=col, anchor="mm")
        d.text((bx + bw / 2, by + 228), lab, font=f(MONO, 24), fill=INK, anchor="mm")
    return save(img, tmp / f"{idx:02d}_issue{row['issue']:03d}.jpg")


def t3_outro(cfg, issues, days, tmp):
    total = cfg["total_issues"]
    hi = issues[-1]["issue"]
    img = _bg_news()
    _masthead(img, 70)
    d = ImageDraw.Draw(img)
    d.text((SW / 2, 300), f"{hi} DOWN,", font=f(COND, 170), fill=INK, anchor="mm")
    d.text((SW / 2, 450), f"{total - hi} TO GO", font=f(COND, 170), fill=INK, anchor="mm")
    d.line((80, 560, SW - 80, 560), fill=INK, width=3)
    f_tot, c_tot = issues[-1]["friends_total"], issues[-1]["cigs_total"]
    bw = (SW - 120 - 30) // 2
    for i, (lab, val, col) in enumerate([("FRIENDS BURNED", f_tot, EMBER), ("CIGS SMOKED", c_tot, INK)]):
        bx = 60 + i * (bw + 30)
        d.rectangle((bx, 620, bx + bw, 860), outline=INK, width=4)
        d.text((bx + bw / 2, 730), str(val), font=f(COND, 150), fill=col, anchor="mm")
        d.text((bx + bw / 2, 820), lab, font=f(MONO, 26), fill=INK, anchor="mm")
    scored = [r for r in issues if r.get("score") is not None]
    if scored:
        best = max(scored, key=lambda r: r["score"])
        d.text((SW / 2, 960), "EDITOR'S PICK", font=f(COND, 64), fill=INK, anchor="mm")
        C.draw_stars(img, int((SW - (5 * 60 + 4 * 12)) / 2), 1010, best["score"], size=60, gap=12)
        d = ImageDraw.Draw(img)
        d.text((SW / 2, 1150), f"#{best['issue']}  —  {best['score']:g}/5", font=f(BOLD, 52), fill=INK, anchor="mm")
    d.line((80, 1250, SW - 80, 1250), fill=INK, width=3)
    d.rectangle((60, 1540, SW - 60, 1760), fill=INK)
    d.text((SW / 2, 1600), "DAILY COUNTDOWN", font=f(MONO, 28), fill=PAPER, anchor="mm")
    d.text((SW / 2, 1670), cfg["handle"], font=f(COND, 76), fill=PAPER, anchor="mm")
    d.text((SW / 2, 1730), "FULL REVIEWS ON YOUTUBE · BATDAN", font=f(MONO, 24), fill=PAPER, anchor="mm")
    return save(img, tmp / "99_outro.jpg")


# =========================================================================
# 4 — SMOKE & EMBER
# =========================================================================

_smoke_bg = None


def _bg_smoke():
    global _smoke_bg
    if _smoke_bg is not None:
        return _smoke_bg.copy()
    grad = Image.linear_gradient("L").resize((SW, SH))
    bg = ImageOps.colorize(grad, black=(9, 7, 6), white=(28, 19, 13)).convert("RGBA")
    # ember floor glow
    eg = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(eg).ellipse((-220, SH - 460, SW + 220, SH + 320), fill=130)
    bg.alpha_composite(glow_mask(eg, (255, 120, 40), 130, 0.55))
    # smoke wisps
    small = Image.effect_noise((SW // 4, SH // 4), 70).filter(ImageFilter.GaussianBlur(10))
    m = small.point(lambda v: int(max(0, v - 118) * 1.7)).resize((SW, SH)).filter(ImageFilter.GaussianBlur(9))
    smoke = Image.new("RGBA", (SW, SH), (158, 150, 150, 0))
    smoke.putalpha(m.point(lambda v: int(v * 0.33)))
    bg.alpha_composite(smoke)
    vig = Image.radial_gradient("L").resize((SW, SH)).point(lambda v: int(max(0, v - 70) * 0.9))
    bg.paste((0, 0, 0), mask=vig)
    _smoke_bg = bg
    return bg.copy()


def _ember_rule(d, y, w=360):
    d.line((SW / 2 - w / 2, y, SW / 2 + w / 2, y), fill=AMBER, width=3)


def t4_intro(cfg, lo, hi, days, tmp):
    img = _bg_smoke()
    C.badge(img, SW // 2 - 88, 280, 176)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 620, cfg["series"], f(ANTON, 98), WHITE, 6, "center")
    C.draw_tracked(d, SW / 2, 678, "40TH ANNIVERSARY COUNTDOWN", f(SEMI, 28), AMBER, 5, "center")
    C.glow_text(img, (SW / 2 - C.tracked_width("THE NEXT FIVE", f(ANTON, 100), 2) / 2, 920),
                "THE NEXT FIVE", f(ANTON, 100), WHITE, (255, 120, 40), radius=26)
    d = ImageDraw.Draw(img)
    d.text((SW / 2, 1000), "another five, up in smoke", font=f(ITAL, 40), fill=MUTED, anchor="mm")
    C.draw_tracked(d, SW / 2, 1070, f"ISSUES {lo}–{hi}", f(BOLD, 44), AMBER, 4, "center")
    C.glow_text(img, (SW / 2 - f(ANTON, 230).getlength(str(days)) / 2, 1430), str(days),
                f(ANTON, 230), WHITE, (255, 120, 40), radius=28)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1510, "DAYS TO GO", f(ANTON, 52), AMBER, 4, "center")
    C.draw_tracked(d, SW / 2, 1564, "UNTIL #1 TURNS 40", f(SEMI, 28), MUTED, 3, "center")
    return save(img, tmp / "00_intro.jpg")


def t4_issue(cfg, row, card_path, idx, total, tmp):
    img = _bg_smoke()
    d = ImageDraw.Draw(img)
    C.badge(img, 56, 70, 92)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, 172, 116, cfg["series"], f(ANTON, 44), WHITE, 4)
    C.draw_tracked(d, 174, 150, f"RECAP · {idx} OF {total}", f(SEMI, 26), AMBER, 4)
    cw = 940
    card = hero(card_path, cw)
    cx, cy = (SW - cw) // 2, 260
    card_shadow(img, card, cx, cy, radius=30, alpha=190)
    d = ImageDraw.Draw(img)
    fy = cy + card.height + 56
    _ember_rule(d, fy, 420)
    C.draw_tracked(d, SW / 2, fy + 60, "RUNNING TALLY", f(SEMI, 28), MUTED, 6, "center")
    ny = fy + 160
    flame, cig = C.flame_icon(64), C.cigarette_icon(104, 64)
    img.alpha_composite(flame, (268, ny - 64))
    d = ImageDraw.Draw(img)
    d.text((348, ny), f"{row['friends_total']}", font=f(ANTON, 72), fill=WHITE, anchor="ls")
    img.alpha_composite(cig, (604, ny - 56))
    d = ImageDraw.Draw(img)
    d.text((724, ny), f"{row['cigs_total']}", font=f(ANTON, 72), fill=AMBER, anchor="ls")
    return save(img, tmp / f"{idx:02d}_issue{row['issue']:03d}.jpg")


def t4_outro(cfg, issues, days, tmp):
    total = cfg["total_issues"]
    hi = issues[-1]["issue"]
    img = _bg_smoke()
    C.badge(img, SW // 2 - 80, 150, 160)
    C.glow_text(img, (SW / 2 - C.tracked_width(f"{hi} DOWN", f(ANTON, 116), 4) / 2, 480),
                f"{hi} DOWN", f(ANTON, 116), WHITE, (255, 120, 40), radius=26)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 548, f"{total - hi} TO GO", f(BOLD, 52), AMBER, 4, "center")
    f_tot, c_tot = issues[-1]["friends_total"], issues[-1]["cigs_total"]
    _ember_rule(d, 648, 420)
    C.draw_tracked(d, SW / 2, 716, "THE TALLY SO FAR", f(SEMI, 32), MUTED, 6, "center")

    def stat(base_y, icon, number, label, col=WHITE):
        fo = f(ANTON, 120)
        s = str(number)
        nw = fo.getlength(s)
        gap = 30
        x0 = (SW - (icon.width + gap + nw)) / 2
        img.alpha_composite(icon, (int(x0), int(base_y - icon.height + 6)))
        dd = ImageDraw.Draw(img)
        dd.text((x0 + icon.width + gap, base_y), s, font=fo, fill=col, anchor="ls")
        C.draw_tracked(dd, SW / 2, base_y + 48, label, f(SEMI, 30), AMBER, 3, "center")

    stat(848, C.flame_icon(92), f_tot, "FRIENDS BURNED")
    stat(1060, C.cigarette_icon(150, 92), c_tot, "CIGARETTES SMOKED", col=AMBER)
    scored = [r for r in issues if r.get("score") is not None]
    if scored:
        best = max(scored, key=lambda r: r["score"])
        d = ImageDraw.Draw(img)
        _ember_rule(d, 1180, 420)
        C.draw_tracked(d, SW / 2, 1248, "PICK OF THE FIVE", f(SEMI, 32), MUTED, 6, "center")
        C.draw_stars(img, int((SW - (5 * 58 + 4 * 12)) / 2), 1296, best["score"], size=58, gap=12)
        d = ImageDraw.Draw(img)
        C.draw_tracked(d, SW / 2, 1430, f"#{best['issue']}   ·   {best['score']:g}/5", f(BOLD, 50), GOLD, 2, "center")
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1560, "DAILY COUNTDOWN", f(SEMI, 30), MUTED, 5, "center")
    C.draw_tracked(d, SW / 2, 1626, cfg["handle"], f(ANTON, 60), AMBER, 2, "center")
    C.draw_tracked(d, SW / 2, 1716, "FULL REVIEWS ON YOUTUBE · BATDAN", f(SEMI, 28), MUTED, 4, "center")
    return save(img, tmp / "99_outro.jpg")


# =========================================================================
# 5 — MIDWINTER (one-off dark Christmas special; not in the rotation)
# =========================================================================

XRED = (198, 42, 44)
XGREEN = (54, 128, 78)
FROST = (214, 230, 242)

_xmas_base = None


def _snowflake(d, cx, cy, R, color, w=3):
    for k in range(6):
        a = math.radians(k * 60)
        d.line((cx, cy, cx + R * math.cos(a), cy + R * math.sin(a)), fill=color, width=w)
        for s in (0.5, 0.78):
            bx, by = cx + R * s * math.cos(a), cy + R * s * math.sin(a)
            for da in (-38, 38):
                a2 = a + math.radians(da)
                d.line((bx, by, bx + R * 0.24 * math.cos(a2), by + R * 0.24 * math.sin(a2)),
                       fill=color, width=max(1, w - 1))


def _xmas_bg():
    """Cold midwinter base: blue-black gradient + frost corners + string-light bokeh."""
    global _xmas_base
    if _xmas_base is not None:
        return _xmas_base.copy()
    grad = Image.linear_gradient("L").resize((SW, SH))
    bg = ImageOps.colorize(grad, black=(6, 8, 16), white=(16, 21, 36)).convert("RGBA")
    # frost glows, upper corners
    for fx in (120, SW - 120):
        fg = Image.new("L", (SW, SH), 0)
        ImageDraw.Draw(fg).ellipse((fx - 360, -360, fx + 360, 360), fill=90)
        bg.alpha_composite(glow_mask(fg, (150, 180, 220), 120, 0.5))
    # distant warm window glow, bottom centre
    wg = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(wg).ellipse((SW / 2 - 320, SH - 300, SW / 2 + 320, SH + 260), fill=70)
    bg.alpha_composite(glow_mask(wg, (255, 150, 70), 120, 0.4))
    # string-light bokeh across the top
    rnd = random.Random(7)
    bok = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bok)
    for _ in range(16):
        x, y, r = rnd.randint(30, SW - 30), rnd.randint(50, 300), rnd.randint(9, 20)
        c = rnd.choice([XRED, XGREEN, GOLD, (70, 140, 255)])
        bd.ellipse((x - r, y - r, x + r, y + r), fill=c + (rnd.randint(45, 95),))
    bg.alpha_composite(bok.filter(ImageFilter.GaussianBlur(9)))
    vig = Image.radial_gradient("L").resize((SW, SH)).point(lambda v: int(max(0, v - 60) * 0.95))
    bg.paste((0, 0, 0), mask=vig)
    _xmas_base = bg
    return bg.copy()


def _snow(img, seed, n=140):
    rnd = random.Random(seed)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for _ in range(n):
        x, y = rnd.randint(0, SW), rnd.randint(0, SH)
        r = rnd.choice([2, 2, 3, 3, 4, 5])
        d.ellipse((x - r, y - r, x + r, y + r), fill=(236, 243, 251, rnd.randint(70, 185)))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(0.6)))


def _snowcap(img, cx, cy, cw):
    cap = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(cap).rounded_rectangle((cx - 10, cy - 16, cx + cw + 10, cy + 20),
                                          radius=16, fill=(240, 246, 251, 230))
    img.alpha_composite(cap.filter(ImageFilter.GaussianBlur(5)))


def _flake_rule(img, y, color=FROST):
    d = ImageDraw.Draw(img)
    d.line((SW / 2 - 230, y, SW / 2 - 60, y), fill=color, width=2)
    d.line((SW / 2 + 60, y, SW / 2 + 230, y), fill=color, width=2)
    _snowflake(d, SW / 2, y, 26, color, 3)


def t5_intro(cfg, lo, hi, days, tmp):
    img = _xmas_bg()
    _snow(img, seed=1)
    C.badge(img, SW // 2 - 88, 270, 176)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 606, cfg["series"], f(ANTON, 94), WHITE, 6, "center")
    C.draw_tracked(d, SW / 2, 664, "A DARK CHRISTMAS SPECIAL", f(SEMI, 28), XRED, 5, "center")
    C.glow_text(img, (SW / 2 - C.tracked_width("GHOSTS OF", f(ANTON, 104), 3) / 2, 860),
                "GHOSTS OF", f(ANTON, 104), FROST, (70, 120, 200), radius=24)
    C.glow_text(img, (SW / 2 - C.tracked_width("ISSUES PAST", f(ANTON, 104), 3) / 2, 980),
                "ISSUES PAST", f(ANTON, 104), FROST, (70, 120, 200), radius=24)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1096, f"ISSUES {lo}–{hi}", f(BOLD, 44), XGREEN, 4, "center")
    _flake_rule(img, 1180)
    C.glow_text(img, (SW / 2 - f(ANTON, 230).getlength(str(days)) / 2, 1470), str(days),
                f(ANTON, 230), FROST, (70, 120, 200), radius=26)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1548, "DAYS TO GO", f(ANTON, 52), XRED, 4, "center")
    C.draw_tracked(d, SW / 2, 1602, "UNTIL #1 TURNS 40", f(SEMI, 28), MUTED, 3, "center")
    return save(img, tmp / "00_intro.jpg")


def t5_issue(cfg, row, card_path, idx, total, tmp):
    img = _xmas_bg()
    _snow(img, seed=10 + idx)
    d = ImageDraw.Draw(img)
    C.badge(img, 56, 70, 92)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, 172, 116, cfg["series"], f(ANTON, 44), WHITE, 4)
    C.draw_tracked(d, 174, 150, f"RECAP · {idx} OF {total}", f(SEMI, 26), XRED, 4)
    cw = 940
    card = hero(card_path, cw)
    cx, cy = (SW - cw) // 2, 262
    card_shadow(img, card, cx, cy, radius=30, alpha=190)
    _snowcap(img, cx, cy, cw)
    d = ImageDraw.Draw(img)
    fy = cy + card.height + 54
    _flake_rule(img, fy)
    C.draw_tracked(d, SW / 2, fy + 66, "RUNNING TALLY", f(SEMI, 28), MUTED, 6, "center")
    ny = fy + 166
    flame, cig = C.flame_icon(64), C.cigarette_icon(104, 64)
    img.alpha_composite(flame, (268, ny - 64))
    d = ImageDraw.Draw(img)
    d.text((348, ny), f"{row['friends_total']}", font=f(ANTON, 72), fill=FROST, anchor="ls")
    img.alpha_composite(cig, (604, ny - 56))
    d = ImageDraw.Draw(img)
    d.text((724, ny), f"{row['cigs_total']}", font=f(ANTON, 72), fill=AMBER, anchor="ls")
    return save(img, tmp / f"{idx:02d}_issue{row['issue']:03d}.jpg")


def t5_outro(cfg, issues, days, tmp):
    total = cfg["total_issues"]
    hi = issues[-1]["issue"]
    img = _xmas_bg()
    _snow(img, seed=99)
    C.badge(img, SW // 2 - 80, 150, 160)
    C.glow_text(img, (SW / 2 - C.tracked_width(f"{hi} DOWN", f(ANTON, 116), 4) / 2, 470),
                f"{hi} DOWN", f(ANTON, 116), FROST, (70, 120, 200), radius=24)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 538, f"{total - hi} TO GO", f(BOLD, 52), XRED, 4, "center")
    _flake_rule(img, 648)
    f_tot, c_tot = issues[-1]["friends_total"], issues[-1]["cigs_total"]
    C.draw_tracked(d, SW / 2, 716, "THE TALLY SO FAR", f(SEMI, 32), MUTED, 6, "center")

    def stat(base_y, icon, number, label, col=FROST):
        fo = f(ANTON, 120)
        s = str(number)
        nw = fo.getlength(s)
        gap = 30
        x0 = (SW - (icon.width + gap + nw)) / 2
        img.alpha_composite(icon, (int(x0), int(base_y - icon.height + 6)))
        dd = ImageDraw.Draw(img)
        dd.text((x0 + icon.width + gap, base_y), s, font=fo, fill=col, anchor="ls")
        C.draw_tracked(dd, SW / 2, base_y + 48, label, f(SEMI, 30), XGREEN, 3, "center")

    stat(846, C.flame_icon(92), f_tot, "FRIENDS BURNED")
    stat(1056, C.cigarette_icon(150, 92), c_tot, "CIGARETTES SMOKED", col=AMBER)
    scored = [r for r in issues if r.get("score") is not None]
    if scored:
        best = max(scored, key=lambda r: r["score"])
        _flake_rule(img, 1176)
        d = ImageDraw.Draw(img)
        C.draw_tracked(d, SW / 2, 1244, "PICK OF THE FIVE", f(SEMI, 32), MUTED, 6, "center")
        C.draw_stars(img, int((SW - (5 * 58 + 4 * 12)) / 2), 1292, best["score"], size=58, gap=12)
        d = ImageDraw.Draw(img)
        C.draw_tracked(d, SW / 2, 1426, f"#{best['issue']}   ·   {best['score']:g}/5", f(BOLD, 50), GOLD, 2, "center")
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW / 2, 1554, "SEASON'S GREETINGS FROM", f(SEMI, 30), XRED, 4, "center")
    C.draw_tracked(d, SW / 2, 1624, cfg["handle"], f(ANTON, 60), FROST, 2, "center")
    C.draw_tracked(d, SW / 2, 1714, "FULL REVIEWS ON YOUTUBE · BATDAN", f(SEMI, 28), MUTED, 4, "center")
    return save(img, tmp / "99_outro.jpg")


# =========================================================================
# registry + rotation
# =========================================================================

TEMPLATES = {
    1: {
        "name": "Dossier",
        "intro": t1_intro, "issue": t1_issue, "outro": t1_outro,
        "title": lambda lo, hi: f"Hellblazer Case File #{lo}–{hi} | Reading All 300 Before the 40th Anniversary",
        "opener": lambda lo, hi, rem, anniv: (
            f"Case file {lo}–{hi}: closed. {rem} still open before John Constantine's solo debut turns 40 on {anniv}."),
    },
    2: {
        "name": "Neon Occult",
        "intro": t2_intro, "issue": t2_issue, "outro": t2_outro,
        "title": lambda lo, hi: f"Hellblazer #{lo}–{hi}: The Occult Countdown | Reading All 300 Before 40",
        "opener": lambda lo, hi, rem, anniv: (
            f"Five more summoned — Hellblazer #{lo}–{hi}, done. {rem} to go before #1 turns 40 on {anniv}."),
    },
    3: {
        "name": "Newsprint",
        "intro": t3_intro, "issue": t3_issue, "outro": t3_outro,
        "title": lambda lo, hi: f"Hellblazer #{lo}–{hi}: The Evidence | Reading Every Issue Before the 40th",
        "opener": lambda lo, hi, rem, anniv: (
            f"Hot off the press: Hellblazer #{lo}–{hi} reviewed. {rem} left before #1 turns 40 on {anniv}."),
    },
    4: {
        "name": "Smoke & Ember",
        "intro": t4_intro, "issue": t4_issue, "outro": t4_outro,
        "title": lambda lo, hi: f"Hellblazer #{lo}–{hi} Recap | 300-Issue Countdown to the 40th Anniversary",
        "opener": lambda lo, hi, rem, anniv: (
            f"Another five, up in smoke — Hellblazer #{lo}–{hi}. {rem} to go before #1 turns 40 on {anniv}."),
    },
    5: {
        "name": "Midwinter",
        "intro": t5_intro, "issue": t5_issue, "outro": t5_outro,
        "title": lambda lo, hi: f"Hellblazer #{lo}–{hi}: A Dark Christmas Special | Reading All 300 Before the 40th",
        "opener": lambda lo, hi, rem, anniv: (
            f"Season's greetings from the pit — Hellblazer #{lo}–{hi} by cold midwinter light. "
            f"{rem} to go before #1 turns 40 on {anniv}."),
    },
}

# Only 1-4 auto-rotate; 5 (Midwinter) is a one-off summoned with --template 5.
ROTATION = [1, 2, 3, 4]


def pick_template(milestone: int) -> int:
    """Cycle the four templates by 5-block so consecutive Shorts differ."""
    return ROTATION[((milestone // 5) - 1) % len(ROTATION)]
