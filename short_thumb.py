#!/usr/bin/env python3
"""Reusable vertical (1080x1920) thumbnail generator for the recap Shorts.

For a 5-issue block it builds a thumbnail with the Hellblazer logo prominent,
the five real covers, the running body-count tally and BatDan branding. The
accent colour tracks the block's rotating Short template, so thumbnails vary
in step with the videos while staying on-brand.

    python short_thumb.py --milestone 40      # one block (36-40)
    python short_thumb.py --auto              # any completed block missing a thumb
"""
from __future__ import annotations
import os, re, argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import countdown as C
import shorts_templates as T

SW, SH = 1080, 1920
ROOT = Path(__file__).resolve().parent
POSTS = C.POSTS_DIR
SHORTS = ROOT / "public" / "shorts"
HBLOGO = ROOT / "assets" / "hellblazer-logo.png"
COVER_BOX = (67, 439, 453, 1041)   # cover region inside a daily card
WHITE, GOLD, EMBER, MUTED = C.WHITE, C.GOLD, C.EMBER, C.MUTED

# accent keyed to the block's Short template (shorts_templates.pick_template)
ACCENT = {1: (214, 66, 62), 2: (255, 56, 150), 3: (96, 176, 232), 4: (255, 158, 66)}
# optional arc label per milestone (Delano era); unknown blocks just say RECAP
ARC = {5: "THE OPENING SALVO", 10: "AMERICA & THE CRUSADE", 15: "THE FEAR MACHINE",
       20: "THE FEAR MACHINE", 25: "GUESTS & NEWCASTLE", 30: "THE FAMILY MAN",
       35: "THE FAMILY MAN", 40: "THE LONG GOODBYE"}


def fo(n, s): return C.font(n, s)


def cover_for(issue: int) -> Image.Image | None:
    p = POSTS / f"hb-{issue:03d}.jpg"
    if not p.exists():
        return None
    return Image.open(p).convert("RGB").crop(COVER_BOX)


def tally_for(issue: int, rows: dict | None) -> tuple[int, int] | None:
    if rows and issue in rows and rows[issue].get("friends_total") is not None:
        r = rows[issue]
        return int(r["friends_total"]), int(r["cigs_total"])
    tp = POSTS / f"hb-{issue:03d}.txt"
    if tp.exists():
        t = tp.read_text()
        mf = re.search(r"Friends burned:.*?total (\d+)", t)
        mc = re.search(r"Cigs:.*?total (\d+)", t)
        if mf and mc:
            return int(mf.group(1)), int(mc.group(1))
    return None


def build_thumb(milestone: int, rows: dict | None = None, out: Path | None = None) -> Path | None:
    lo, hi = milestone - 4, milestone
    covers = [cover_for(i) for i in range(lo, hi + 1)]
    if any(c is None for c in covers):
        print(f"thumb {lo}-{hi}: missing cover(s) — skipped")
        return None
    tpl = T.pick_template(milestone)
    acc = ACCENT.get(tpl, (255, 158, 66))
    glow = (255, 120, 40)
    arc = ARC.get(milestone, "")
    out = out or SHORTS / f"hb-{lo:03d}-{hi:03d}-thumb.jpg"

    img = T._bg_smoke()
    d = ImageDraw.Draw(img)
    # Hellblazer logo, prominent
    logo = Image.open(HBLOGO).convert("RGBA")
    lw = 940; lh = int(logo.height * lw / logo.width)
    logo = logo.resize((lw, lh), Image.LANCZOS)
    lx, ly = (SW - lw) // 2, 170
    a = logo.split()[3]
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.paste(Image.new("RGBA", logo.size, (0, 0, 0, 220)), (lx + 4, ly + 10), a)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(logo, (lx, ly))
    d = ImageDraw.Draw(img)
    # big ISSUES X-Y
    yt = ly + lh + 110
    label = f"ISSUES {lo}-{hi}"
    C.glow_text(img, (SW/2 - C.tracked_width(label, fo(C.ANTON, 150), 3)/2, yt),
                label, fo(C.ANTON, 150), WHITE, glow, radius=30)
    d = ImageDraw.Draw(img)
    sub = f"RECAP · {arc}" if arc else "RECAP"
    C.draw_tracked(d, SW/2, yt + 96, sub, fo(C.SEMI, 40), acc, 4, "center")
    # 5 covers
    cw, gap = 184, 16
    ch = int(cw / 0.64)
    total = 5 * cw + 4 * gap
    x0 = (SW - total) // 2
    cy = yt + 190
    for k, cov in enumerate(covers):
        c = cov.convert("RGBA").resize((cw, ch), Image.LANCZOS)
        x = x0 + k * (cw + gap)
        sh2 = Image.new("RGBA", img.size, (0, 0, 0, 0))
        sh2.paste(Image.new("RGBA", (cw, ch), (0, 0, 0, 200)), (x + 4, cy + 8))
        img.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(10)))
        img.alpha_composite(c, (x, cy))
        ImageDraw.Draw(img).rectangle((x, cy, x + cw - 1, cy + ch - 1), outline=acc, width=3)
    d = ImageDraw.Draw(img)
    # tally
    tal = tally_for(hi, rows)
    if tal:
        fr, cg = tal
        ty = cy + ch + 150
        fl, ci = C.flame_icon(84), C.cigarette_icon(140, 84)

        def stat(cx, icon, num, col):
            s = str(num); fw = fo(C.ANTON, 96).getlength(s); sx = cx - (icon.width + 26 + fw) / 2
            img.alpha_composite(icon, (int(sx), int(ty - icon.height + 8)))
            dd = ImageDraw.Draw(img)
            dd.text((sx + icon.width + 26, ty), s, font=fo(C.ANTON, 96), fill=col, anchor="ls")
        stat(SW/2 - 210, fl, fr, WHITE)
        stat(SW/2 + 210, ci, cg, acc)
        C.draw_tracked(d, SW/2, ty + 58, "BODY COUNT SO FAR", fo(C.SEMI, 32), MUTED, 5, "center")
    # footer
    C.badge(img, SW//2 - 70, SH - 320, 140)
    d = ImageDraw.Draw(img)
    C.draw_tracked(d, SW/2, SH - 150, "DAILY COUNTDOWN · @batdan_d", fo(C.SEMI, 34), WHITE, 3, "center")
    C.draw_tracked(d, SW/2, SH - 100, "SUBSCRIBE · BATDAN", fo(C.ANTON, 44), acc, 4, "center")

    out.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(out, "JPEG", quality=94)
    print(f"thumb [{T.TEMPLATES[tpl]['name']}] -> {out}")
    return out


def build_auto():
    for mp4 in sorted(SHORTS.glob("hb-*-*.mp4")):
        m = re.match(r"hb-(\d+)-(\d+)\.mp4$", mp4.name)
        if not m:
            continue
        hi = int(m.group(2))
        thumb = SHORTS / f"{mp4.stem}-thumb.jpg"
        if not thumb.exists():
            build_thumb(hi)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--milestone", type=int)
    ap.add_argument("--auto", action="store_true")
    a = ap.parse_args()
    if a.auto:
        build_auto()
    elif a.milestone:
        build_thumb(a.milestone)
    else:
        ap.error("pass --auto or --milestone N")
