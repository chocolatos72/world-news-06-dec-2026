#!/usr/bin/env python3
"""Berita 6 December 2026 - news-image-20261206 entry (fresh build, session of 6 Dec).
REVISION ROUND 4 (Sari: "Udah", 22:41 WIB 6 Dec) - five small changes,
all inside the round 3 layout:
1. Top-right RED BOX REMOVED: no box/background at all. The 4 lines
   stay top-right, RIGHT-ALIGNED (flush right, ending x1008), WHITE,
   ALL BOLD: "40 STORIES" 15pt bold + "6 CONTINENTS" / "EVERY STORY
   DATED SUN 6 DEC" / "TIMES UTC" all 12px BOLD (sub-lines were
   regular). Same y positions (12/31/43/55). Masthead "6" stays white.
2. Card footer "6 Dec . source" DARKER + BIGGER + SAME POSITION:
   MUTED grey (96,96,96) 9pt -> near-black INK 10pt, bottom-right
   corner on EVERY card INCLUDING the hero (hero footer moves from
   bottom-left to bottom-right, sharing the bottom row with the red
   banner line on the left, exactly like the small cards).
3. Titles touching the tag pill: small-card titles moved down y+20 ->
   y+24 so the first line clears the pill (pill ends y+22). Measured:
   #2/#3/#4/#5/#10 first lines reached 246-317px vs the 245px limit.
   Hero title already clears (starts y+30, pill ends y+26), unchanged.
4. Continent legend below the map moved down 8px (gap from the map
   bottom) so it does not stick to the map; still inside the panel.
5. "Every story" DATE CHECK footer stays 10pt: 11pt measures 1062px
   vs 992px available (70px over) and cannot fit on one line without
   cutting explanatory words; 2 lines would need ~13px from the map /
   list, which would hurt readability. 10pt kept, wording unchanged.
TIDY-UP (Sari: "Sesuain aja", 22:55 WIB 6 Dec) - even spacing, no
holes, no cramped gaps; scenes more news-focused; number badge on
EVERY scene, top-right, continent-coloured:
1. Manual title line-breaks (Sari's exact "dipangkas"): #2 "Eisenkot's
   midnight deadline" / "to form the government" ("a" dropped, her
   wording); #3 "Gaza: Hamas chief killed in" / "overnight strike";
   #10 "US rebukes China over" / "water cannon". Implemented as "\n"
   in the title data; wrap() splits on "\n" first. All other titles
   wrap as before. No other wording changed.
2. Even vertical spacing in ALL pictured cards (hero + #2-#11):
   leading stays round 3 (title 17, sub 13). Each card's title y is
   chosen so it clears the tag pill (y+20 if its first line ends 2px
   short of the pill's left edge, else y+24), then the spare vertical
   space is spread EVENLY over the gaps (label->title, title->sub,
   sub->banner) - 1-line titles no longer leave one big hole at the
   bottom, 2-line titles are not cramped. Hero gaps evened too
   (~7px between every row; was 7/2/2/18 with a hole at the bottom).
   Banner/footer stay pinned to the card bottom. No letter size
   changed. (Only #2, a 2-line title that must stay at y+24, keeps
   tight lower gaps of 1-2px em-box; its ink gaps are ~3-4px.)
3. Scenes: Knesset clock + moon moved left (clock was ~6px from the
   scene's right edge and read as cut off; now ~19px margin); Hormuz
   sun, F1 rightmost floodlight and SCS sun haze moved left so they
   clear the new top-right badges. No scene subject changed.
4. Number badge on EVERY scene, TOP-RIGHT, CONTINENT-coloured
   (REGION colour, white bold number): hero 44px, small cards 28px.
   #1/#2/#3 badges moved from top-left gold to top-right
   continent-coloured; #4-#11 gain badges. Colours match the map pins.
ROUND 6 (Sari, 23:09-23:12 WIB 6 Dec) - five corrections + one
addition, all inside the round 5 layout:
1. Number badges move TOP-RIGHT -> TOP-LEFT (Sari corrected her
   22:58 "kanan atas" to "kiri atas"). All 11 scenes, continent
   colours kept, hero 44px, small cards 28px. Scene elements that
   collided with the top-left badge are moved (F1 left floodlight
   0.15w -> 0.28w; Azores rain starts below the badge).
2. Card #6 (Azores) scene fixed: the top-right storm cloud was CUT
   at the right edge (measured max x=149/150) and the blue car sat
   only 6px from it - clouds and cars pulled inside with clear
   margins; every element fully inside its frame (also fixed: F1
   speed lines ran 3px past the scene's left edge; all other scenes
   checked for edge-touching elements).
3. Scenes MORE REALISTIC AND DETAILED (Sari: "kurang real dan
   detail"): more elements, finer shapes, more lifelike proportions
   and detail in buildings, vehicles, people and nature. No photos;
   subjects unchanged; each scene still reads as its news.
4. MORE CONTRAST, LESS BLACK (Sari: "ga kontras, banyak yang
   hitam"): dark scenes brightened - dusk/deep-blue skies instead of
   black, lighter seas/grounds, brighter highlights; main subjects
   pop against the background.
5. Top-right masthead block shifted LEFT 10px (x1008 -> x998) so it
   no longer hugs the page's right edge/line. Right-aligned, white,
   bold, text unchanged.
6. ADDITION (Sari 23:12 WIB): tighten label->title and title->sub
   gaps and ENLARGE the letters to fill empty space ("jangan ada
   jarak banyak... gedein aja lagi hurufnya biar rapih") - this
   overrides the earlier no-letter-size-change rule. Small cards:
   1-line titles get 18pt title / 13pt sub / 11pt label + banner
   (all 1-line titles stay 1 line at 18pt, measured 249-306px <
   325px; all subs fit at 13pt, max 307px); 2-line titles keep 15pt
   title / 12pt sub / 10pt label + banner (no room to grow without
   cramping or touching the pill). Hero: 22pt title (measured 532px
   < 574px, 1 line), 13pt sub, 12pt WHY, 11pt label. The three
   manual re-breaks (#2/#3/#10) still break exactly as specified;
   no title touches its pill (pill clearance re-checked at the new
   sizes); no title wraps onto an extra line.
Everything else stays round 4: horizontal cards, pills in the text
area, red banner as a red bold line in the text area, scenes fully
visible (continent-coloured number badges in the top-LEFT scene
corners), WHY only on hero, DATE CHECK full-width at the bottom, map
336x168, map LEFT + list RIGHT, list 12pt, masthead navy + all white
text, zero em-dashes.
Layout (1024x1024, measured): masthead y8-88 (80); IN NUMBERS y90-134
(44); UTC y136-160 (24); hero #1 y163-281 (118, scene 400x116);
horizontal cards y284-732 (5 rows x 88, pitch 90); bottom y734-988
(254, list leading 15, map 336x168, legend rows y952/y966); DATE
CHECK y990-1024 (34, pink strip 19 + footer 15). Fits exactly 1024.
Content: our own 40 verified 6 Dec stories from trial/STORIES.md.
Stdlib + Pillow only. No network, no randomness, no timestamps.
Deterministic. Writes /output/entry.png (MAKEFUN_OUTPUT_DIR or ./out).
1024x1024, <=1 MiB. All scenes code-drawn. No em-dash anywhere
(hyphens only)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 232)
NAVY = (27, 42, 74)
INK = (26, 26, 26)
MUTED = (96, 96, 96)
WHITE = (255, 255, 255)
CREAM = (255, 251, 240)
GOLD = (201, 162, 39)
GOLD_DEEP = (166, 124, 28)  # deep gold, for text on white (the "6")
OCEAN = (188, 217, 234)
LAND = (168, 198, 154)
REGION = {"ASIA": (198, 74, 60), "EUROPE": (46, 111, 180), "AFRICA": (214, 138, 32),
          "AMERICAS": (46, 139, 87), "OCEANIA": (122, 90, 168), "MIDDLE EAST": (178, 102, 32)}
TAGC = {"CLAIM": (178, 34, 34), "CONFIRMED": (34, 120, 60), "REPORTED": (180, 130, 20),
        "SCHEDULED": (27, 42, 74), "OFFICIAL": (40, 90, 160)}
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(d, text, fnt, max_w):
    # Greedy word wrap. A "\n" in the text forces a manual line break
    # (tidy-up: Sari's exact re-breaks for #2/#3/#10 so line 2 is a full
    # phrase, not a lone orphan word). Titles without "\n" wrap exactly
    # as before (single segment).
    lines = []
    for seg in text.split("\n"):
        cur = ""
        for w in seg.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=fnt) <= max_w:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def block(d, x, y, text, fnt, color, max_w, leading, max_lines=None):
    n = 0
    for ln in wrap(d, text, fnt, max_w):
        if max_lines is not None and n >= max_lines:
            break
        d.text((x, y), ln, font=fnt, fill=color)
        y += leading
        n += 1
    return y


def vgrad(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([x, y + i, x + w, y + i], fill=c)


def flame(d, cx, base_y, s):
    # layered flame: red outer, orange mid, yellow core
    d.polygon([(cx - 0.55 * s, base_y), (cx - 0.25 * s, base_y - 1.1 * s),
               (cx, base_y - 1.6 * s), (cx + 0.3 * s, base_y - 1.0 * s),
               (cx + 0.55 * s, base_y)], fill=(200, 60, 20))
    d.polygon([(cx - 0.38 * s, base_y), (cx - 0.15 * s, base_y - 0.8 * s),
               (cx, base_y - 1.15 * s), (cx + 0.2 * s, base_y - 0.7 * s),
               (cx + 0.38 * s, base_y)], fill=(240, 130, 30))
    d.polygon([(cx - 0.2 * s, base_y), (cx, base_y - 0.7 * s),
               (cx + 0.2 * s, base_y)], fill=(250, 210, 80))


def smoke(d, cx, top_y, s, n=4):
    for i in range(n):
        yy = top_y + i * int(s * 0.55)
        ww = int(s * (0.9 + i * 0.35))
        d.ellipse([cx - ww // 2, yy, cx + ww // 2, yy + int(s * 0.7)],
                  fill=(120 + i * 8, 118 + i * 8, 115 + i * 8))


def person(d, x, y, s, shirt, skin=(210, 170, 130)):
    # simple rounded figure: head + body, no stick limbs
    d.ellipse([x - int(s * 0.28), y, x + int(s * 0.28), y + int(s * 0.55)], fill=skin)
    d.rounded_rectangle([x - int(s * 0.42), y + int(s * 0.55), x + int(s * 0.42), y + s],
                        radius=int(s * 0.2), fill=shirt)


def tag_pill(d, x, y, tag):
    fnt = F(SANS_B, 10)
    tw = d.textlength(tag, font=fnt) + 12
    d.rounded_rectangle([x - tw, y, x, y + 18], radius=9, fill=TAGC[tag])
    d.text((x - tw / 2, y + 4), tag, font=fnt, fill=WHITE, anchor="ma")


# ---------------------------------------------------------------- scenes
def scene_hormuz(d, x, y, w, h):
    # ROUND 6: brighter dusk sky (deep blue to bright orange horizon)
    # and sea (steel blue, not near-black); more detail: a third tanker
    # mid-distance, portholes + deck railings on both tankers, birds,
    # more fire reflections and wave lines on the water.
    vgrad(d, x, y, w, int(h * 0.55), (64, 84, 128), (232, 140, 70))
    vgrad(d, x, y + int(h * 0.55), w, h - int(h * 0.55), (34, 74, 96), (18, 40, 60))
    # sun low on horizon with a pale halo
    d.ellipse([x + int(w * 0.68), y + int(h * 0.16), x + int(w * 0.82), y + int(h * 0.44)],
              fill=(250, 200, 110))
    d.ellipse([x + int(w * 0.70), y + int(h * 0.18), x + int(w * 0.80), y + int(h * 0.42)],
              fill=(250, 190, 90))
    # birds
    for bx, by in [(0.12, 0.12), (0.18, 0.08), (0.55, 0.1)]:
        px, py = x + int(w * bx), y + int(h * by)
        d.line([px - 5, py, px, py - 3, px + 5, py], fill=(40, 40, 50), width=1)
    # tanker 3 (mid-distance, smaller, between the two burning tankers)
    hx3, hy3, hw3, hh3 = x + int(w * 0.38), y + int(h * 0.66), int(w * 0.16), int(h * 0.14)
    d.rectangle([hx3, hy3, hx3 + hw3, hy3 + hh3], fill=(70, 80, 94))
    d.rectangle([hx3 + int(hw3 * 0.6), hy3 - int(h * 0.08), hx3 + int(hw3 * 0.75), hy3],
                fill=(225, 225, 215))
    d.line([hx3, hy3, hx3 + hw3, hy3], fill=(200, 200, 190), width=1)
    flame(d, hx3 + int(hw3 * 0.5), hy3, int(h * 0.1))
    # tanker 1 (left, burning)
    hx, hy, hw, hh = x + int(w * 0.05), y + int(h * 0.6), int(w * 0.34), int(h * 0.2)
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(62, 72, 86))
    d.rectangle([hx + int(hw * 0.72), hy - int(h * 0.14), hx + int(hw * 0.86), hy], fill=(220, 220, 210))
    d.rectangle([hx + int(hw * 0.1), hy - int(h * 0.06), hx + int(hw * 0.2), hy], fill=(90, 95, 105))
    d.line([hx, hy, hx + hw, hy], fill=(200, 200, 190), width=1)
    for px in [0.08, 0.2, 0.32, 0.44, 0.56, 0.66]:
        d.ellipse([hx + int(hw * px), hy + int(hh * 0.45), hx + int(hw * px) + 3,
                   hy + int(hh * 0.45) + 3], fill=(250, 210, 120))
    flame(d, hx + int(hw * 0.35), hy, int(h * 0.2))
    flame(d, hx + int(hw * 0.55), hy, int(h * 0.15))
    flame(d, hx + int(hw * 0.45), hy, int(h * 0.1))
    smoke(d, hx + int(hw * 0.4), y + int(h * 0.08), int(h * 0.14))
    # tanker 2 (right, burning)
    hx2, hy2, hw2 = x + int(w * 0.58), y + int(h * 0.64), int(w * 0.36)
    d.rectangle([hx2, hy2, hx2 + hw2, hy2 + hh], fill=(56, 66, 80))
    d.rectangle([hx2 + int(hw2 * 0.1), hy2 - int(h * 0.14), hx2 + int(hw2 * 0.24), hy2],
                fill=(220, 220, 210))
    d.line([hx2, hy2, hx2 + hw2, hy2], fill=(200, 200, 190), width=1)
    for px in [0.06, 0.18, 0.3, 0.42, 0.54, 0.66, 0.78]:
        d.ellipse([hx2 + int(hw2 * px), hy2 + int(hh * 0.45), hx2 + int(hw2 * px) + 3,
                   hy2 + int(hh * 0.45) + 3], fill=(250, 210, 120))
    flame(d, hx2 + int(hw2 * 0.5), hy2, int(h * 0.18))
    flame(d, hx2 + int(hw2 * 0.68), hy2, int(h * 0.13))
    smoke(d, hx2 + int(hw2 * 0.55), y + int(h * 0.12), int(h * 0.13))
    # fire reflections on water
    for i, rx in enumerate([0.18, 0.32, 0.44, 0.68, 0.8]):
        d.line([x + int(w * rx), y + int(h * 0.84) + i * 3,
                x + int(w * (rx + 0.08)), y + int(h * 0.84) + i * 3],
               fill=(240, 140, 50), width=2)
    # wave lines
    for i, wy in enumerate([0.72, 0.78, 0.9, 0.95]):
        d.line([x + int(w * (0.05 + i * 0.1)), y + int(h * wy),
                x + int(w * (0.2 + i * 0.1)), y + int(h * wy)],
               fill=(120, 170, 200), width=1)


def scene_knesset(d, x, y, w, h):
    # ROUND 6: brighter dusk sky (deep blue, not near-black) and more
    # detail: flag on the roof, door, steps, bushes, two rows of lit
    # windows, brighter stars.
    vgrad(d, x, y, w, h, (30, 44, 90), (58, 78, 128))
    # stars
    for sx, sy in [(0.08, 0.12), (0.2, 0.07), (0.35, 0.15), (0.55, 0.08), (0.7, 0.14),
                   (0.85, 0.06), (0.93, 0.18), (0.45, 0.05), (0.62, 0.2), (0.12, 0.25)]:
        d.ellipse([x + int(w * sx) - 1, y + int(h * sy) - 1,
                   x + int(w * sx) + 1, y + int(h * sy) + 1], fill=(255, 255, 255))
    # moon (0.68-0.76w, clear of the top-left badge and the clock)
    d.ellipse([x + int(w * 0.68), y + int(h * 0.08), x + int(w * 0.76), y + int(h * 0.3)],
              fill=(240, 238, 220))
    # Knesset building: stone block, columns, flat roof, small dome
    bx, by, bw, bh = x + int(w * 0.08), y + int(h * 0.48), int(w * 0.6), int(h * 0.34)
    d.rectangle([bx, by, bx + bw, by + bh], fill=(216, 201, 163))
    d.rectangle([bx - int(w * 0.02), by - int(h * 0.06), bx + bw + int(w * 0.02), by],
                fill=(200, 184, 144))
    d.ellipse([bx + int(bw * 0.42), by - int(h * 0.2), bx + int(bw * 0.58), by - int(h * 0.04)],
              fill=(190, 173, 130))
    # flag on the roof (white, two blue stripes), right of the dome
    # (clear of the top-left badge and the moon)
    fxp = bx + int(bw * 0.72)
    d.line([fxp, by - int(h * 0.3), fxp, by - int(h * 0.06)], fill=(230, 230, 220), width=2)
    d.rectangle([fxp, by - int(h * 0.3), fxp + 14, by - int(h * 0.22)], fill=(255, 255, 255))
    d.rectangle([fxp, by - int(h * 0.3), fxp + 14, by - int(h * 0.28)], fill=(40, 90, 180))
    d.rectangle([fxp, by - int(h * 0.24), fxp + 14, by - int(h * 0.22)], fill=(40, 90, 180))
    for i in range(7):
        cx = bx + int(bw * (0.08 + i * 0.14))
        d.rectangle([cx, by + int(h * 0.04), cx + 4, by + bh - int(h * 0.04)], fill=(180, 163, 122))
    # two rows of lit windows
    for i in range(6):
        d.rectangle([bx + int(bw * (0.12 + i * 0.14)), by + int(h * 0.1),
                     bx + int(bw * (0.12 + i * 0.14)) + 5, by + int(h * 0.18)],
                    fill=(250, 220, 130))
    for i in range(6):
        d.rectangle([bx + int(bw * (0.12 + i * 0.14)), by + int(h * 0.22),
                     bx + int(bw * (0.12 + i * 0.14)) + 5, by + int(h * 0.3)],
                    fill=(250, 220, 130))
    # door between the middle columns + steps
    d.rectangle([bx + int(bw * 0.46), by + int(h * 0.22), bx + int(bw * 0.54), by + bh],
                fill=(90, 70, 50))
    d.rectangle([bx - 2, by + bh, bx + bw + 2, by + bh + 2], fill=(180, 165, 130))
    d.rectangle([bx - 4, by + bh + 2, bx + bw + 4, by + bh + 4], fill=(165, 150, 115))
    # bushes flanking the building, below the top-left badge
    d.ellipse([x + 2, y + int(h * 0.42), x + 14, y + int(h * 0.52)], fill=(50, 90, 50))
    d.ellipse([x + int(w * 0.9), y + int(h * 0.42), x + w - 2, y + int(h * 0.52)],
              fill=(50, 90, 50))
    # clock near midnight (0.76w with a clear ~19px margin, fully inside)
    ccx, ccy, cr = x + int(w * 0.76), y + int(h * 0.62), int(h * 0.2)
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(250, 248, 235),
              outline=(27, 42, 74), width=2)
    d.line([ccx, ccy, ccx, ccy - cr + 3], fill=(27, 42, 74), width=2)
    d.line([ccx, ccy, ccx + 3, ccy - cr + 6], fill=(27, 42, 74), width=2)
    d.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(38, 46, 72))


def scene_gaza(d, x, y, w, h):
    # ROUND 6: brighter night (deep blue-violet, not black) + more
    # detail: a minaret, denser lit windows, a second smaller blast
    # glow, an ambulance with flashing lights, a crescent moon, stars.
    # The ground strip is drawn BEFORE the ambulance/lights now (round
    # 5 drew the lights first, so the ground covered them).
    vgrad(d, x, y, w, h, (34, 36, 76), (96, 62, 88))
    # stars
    for sx, sy in [(0.06, 0.08), (0.18, 0.05), (0.3, 0.1), (0.45, 0.06), (0.78, 0.08),
                   (0.9, 0.12), (0.55, 0.04)]:
        d.ellipse([x + int(w * sx) - 1, y + int(h * sy) - 1,
                   x + int(w * sx) + 1, y + int(h * sy) + 1], fill=(255, 255, 255))
    # crescent moon (0.26-0.35w, clear of the top-left badge)
    mx, my = x + int(w * 0.26), y + int(h * 0.07)
    d.ellipse([mx, my, mx + 12, my + 12], fill=(240, 238, 220))
    d.ellipse([mx + 4, my - 1, mx + 14, my + 11], fill=(38, 38, 77))
    # skyline of dark buildings (brighter than round 5)
    heights = [0.42, 0.55, 0.38, 0.62, 0.48, 0.58, 0.4, 0.52]
    bx = x
    for i, hh in enumerate(heights):
        bw = w // 8
        by = y + int(h * (0.86 - hh))
        d.rectangle([bx, by, bx + bw - 2, y + int(h * 0.86)], fill=(52, 50, 72))
        for wy in range(4):
            wyy = by + 6 + wy * 10
            if wyy + 5 > y + int(h * 0.86):
                continue
            if (i + wy) % 2 == 0:
                d.rectangle([bx + 4, wyy, bx + 9, wyy + 5],
                            fill=(250, 210, 110))
        bx += bw
    # minaret (tall thin tower with a pointed cap) at the right
    tx0 = x + int(w * 0.88)
    d.rectangle([tx0, y + int(h * 0.3), tx0 + 6, y + int(h * 0.86)], fill=(60, 58, 84))
    d.polygon([(tx0 - 2, y + int(h * 0.3)), (tx0 + 3, y + int(h * 0.18)),
               (tx0 + 8, y + int(h * 0.3))], fill=(70, 68, 96))
    d.rectangle([tx0 + 1, y + int(h * 0.42), tx0 + 5, y + int(h * 0.46)], fill=(250, 210, 110))
    # explosion glow + smoke at one building
    gx = x + int(w * 0.62)
    d.ellipse([gx - 26, y + int(h * 0.5), gx + 26, y + int(h * 0.86)], fill=(230, 110, 40))
    d.ellipse([gx - 14, y + int(h * 0.58), gx + 14, y + int(h * 0.86)], fill=(250, 200, 90))
    smoke(d, gx, y + int(h * 0.06), int(h * 0.16))
    # second smaller blast glow
    gx2 = x + int(w * 0.25)
    d.ellipse([gx2 - 14, y + int(h * 0.62), gx2 + 14, y + int(h * 0.86)], fill=(220, 100, 40))
    d.ellipse([gx2 - 7, y + int(h * 0.68), gx2 + 7, y + int(h * 0.86)], fill=(250, 190, 90))
    # ground, then the street on top of it
    d.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(32, 32, 48))
    # ambulance with flashing lights along the bottom street
    ax = x + int(w * 0.08)
    ay = y + int(h * 0.87)
    d.rectangle([ax, ay, ax + 26, ay + 8], fill=(245, 245, 240))
    d.rectangle([ax + 16, ay - 5, ax + 26, ay], fill=(245, 245, 240))
    d.rectangle([ax + 9, ay + 2, ax + 13, ay + 6], fill=(220, 40, 40))
    d.ellipse([ax + 4, ay + 6, ax + 9, ay + 10], fill=(20, 20, 20))
    d.ellipse([ax + 18, ay + 6, ax + 23, ay + 10], fill=(20, 20, 20))
    d.ellipse([ax + 12, ay - 8, ax + 16, ay - 4], fill=(255, 60, 60))


def scene_gambia(d, x, y, w, h):
    vgrad(d, x, y, w, h, (232, 214, 180), (206, 178, 132))
    # Gambia flag stripe on the wall: red, blue, green bands
    d.rectangle([x, y + int(h * 0.1), x + w, y + int(h * 0.16)], fill=(206, 32, 40))
    d.rectangle([x, y + int(h * 0.16), x + w, y + int(h * 0.21)], fill=(255, 255, 255))
    d.rectangle([x, y + int(h * 0.21), x + w, y + int(h * 0.26)], fill=(30, 80, 180))
    d.rectangle([x, y + int(h * 0.26), x + w, y + int(h * 0.3)], fill=(255, 255, 255))
    d.rectangle([x, y + int(h * 0.3), x + w, y + int(h * 0.36)], fill=(30, 130, 60))
    # wall clock, top-right (clear of the top-left badge)
    ccx, ccy, cr = x + int(w * 0.88), y + int(h * 0.1), 7
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(250, 248, 235),
              outline=(90, 80, 60), width=1)
    d.line([ccx, ccy, ccx, ccy - cr + 2], fill=(40, 40, 40), width=1)
    d.line([ccx, ccy, ccx + 3, ccy], fill=(40, 40, 40), width=1)
    # two counters standing BEHIND the table: whole figures (head + torso +
    # arms reaching down to the table). Drawn first; the table front drawn
    # after covers everything below the tabletop so they read as standing
    # behind it, not floating above it.
    for fx, shirt in [(0.25, (40, 90, 160)), (0.75, (180, 60, 50))]:
        px = x + int(w * fx)
        py = y + int(h * 0.24)
        s = int(h * 0.40)
        # torso
        d.rounded_rectangle([px - int(s * 0.42), py + int(s * 0.55),
                             px + int(s * 0.42), py + s],
                            radius=int(s * 0.2), fill=shirt)
        # arms reaching down to the tabletop
        d.line([px - int(s * 0.34), py + int(s * 0.62),
                px - int(s * 0.12), py + int(s * 0.98)], fill=shirt, width=5)
        d.line([px + int(s * 0.34), py + int(s * 0.62),
                px + int(s * 0.12), py + int(s * 0.98)], fill=shirt, width=5)
        # ID badge on the chest
        d.rectangle([px - 6, py + int(s * 0.66), px + 6, py + int(s * 0.78)],
                    fill=(255, 255, 255), outline=(120, 120, 110), width=1)
        # head on top of the torso
        d.ellipse([px - int(s * 0.28), py, px + int(s * 0.28), py + int(s * 0.55)],
                  fill=(210, 170, 130))
    # table in front: covers the counters below the tabletop
    d.rectangle([x + int(w * 0.06), y + int(h * 0.62), x + int(w * 0.94), y + int(h * 0.72)],
                fill=(120, 82, 50))
    d.line([x + int(w * 0.06), y + int(h * 0.62), x + int(w * 0.94), y + int(h * 0.62)],
           fill=(170, 130, 90), width=1)
    d.rectangle([x + int(w * 0.06), y + int(h * 0.72), x + int(w * 0.94), y + h], fill=(90, 60, 36))
    # ballot boxes sitting on the table
    for i, bx in enumerate([0.06, 0.44, 0.82]):
        bxx = x + int(w * bx)
        d.rectangle([bxx, y + int(h * 0.42), bxx + int(w * 0.14), y + int(h * 0.62)],
                    fill=(245, 245, 238), outline=(120, 120, 110), width=1)
        d.rectangle([bxx + int(w * 0.045), y + int(h * 0.4), bxx + int(w * 0.095),
                     y + int(h * 0.42)], fill=(40, 40, 40))
        d.rectangle([bxx + 3, y + int(h * 0.5), bxx + int(w * 0.14) - 3, y + int(h * 0.54)],
                    fill=(30, 130, 60) if i != 1 else (206, 32, 40))
    # paper ballot stacks on the table
    for px in [0.2, 0.33, 0.62]:
        pxx = x + int(w * px)
        d.rectangle([pxx, y + int(h * 0.55), pxx + int(w * 0.09), y + int(h * 0.62)],
                    fill=(255, 255, 255), outline=(150, 150, 140), width=1)
        d.line([pxx + 3, y + int(h * 0.57), pxx + int(w * 0.09) - 3, y + int(h * 0.57)],
               fill=(120, 120, 120), width=1)


def scene_ladakh(d, x, y, w, h):
    # ROUND 6: more detail - clouds, prayer flags strung between the
    # peaks, hut windows, a small stupa, a child at the end of the
    # voter queue, snow patches on the ground.
    vgrad(d, x, y, w, h, (140, 190, 230), (210, 225, 235))
    # clouds
    for cx, cy, cw in [(0.3, 0.06, 0.16), (0.72, 0.04, 0.14)]:
        d.ellipse([x + int(w * cx), y + int(h * cy), x + int(w * (cx + cw)),
                   y + int(h * (cy + 0.06))], fill=(255, 255, 255))
    # Himalayan peaks
    d.polygon([(x, y + int(h * 0.62)), (x + int(w * 0.22), y + int(h * 0.18)),
               (x + int(w * 0.42), y + int(h * 0.62))], fill=(90, 110, 140))
    d.polygon([(x + int(w * 0.16), y + int(h * 0.3)), (x + int(w * 0.22), y + int(h * 0.18)),
               (x + int(w * 0.28), y + int(h * 0.3))], fill=(255, 255, 255))
    d.polygon([(x + int(w * 0.3), y + int(h * 0.62)), (x + int(w * 0.55), y + int(h * 0.08)),
               (x + int(w * 0.78), y + int(h * 0.62))], fill=(70, 90, 125))
    d.polygon([(x + int(w * 0.48), y + int(h * 0.22)), (x + int(w * 0.55), y + int(h * 0.08)),
               (x + int(w * 0.62), y + int(h * 0.22))], fill=(255, 255, 255))
    d.polygon([(x + int(w * 0.66), y + int(h * 0.62)), (x + int(w * 0.86), y + int(h * 0.3)),
               (x + w, y + int(h * 0.62))], fill=(100, 120, 148))
    d.polygon([(x + int(w * 0.81), y + int(h * 0.4)), (x + int(w * 0.86), y + int(h * 0.3)),
               (x + int(w * 0.91), y + int(h * 0.4))], fill=(255, 255, 255))
    # prayer flags strung between the first two peaks
    fx0, fy0 = x + int(w * 0.22), y + int(h * 0.2)
    fx1, fy1 = x + int(w * 0.55), y + int(h * 0.12)
    d.line([fx0, fy0, fx1, fy1], fill=(80, 70, 60), width=1)
    for i, col in enumerate([(40, 90, 180), (255, 255, 255), (200, 40, 40),
                             (30, 130, 60), (240, 200, 40)]):
        t = 0.15 + i * 0.17
        px = int(fx0 + (fx1 - fx0) * t)
        py = int(fy0 + (fy1 - fy0) * t)
        d.polygon([(px - 3, py), (px + 3, py), (px, py + 6)], fill=col)
    # ground
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(150, 170, 130))
    # snow patches on the ground
    for sx, sy, sw in [(0.4, 0.72, 0.12), (0.68, 0.86, 0.14)]:
        d.ellipse([x + int(w * sx), y + int(h * sy), x + int(w * (sx + sw)),
                   y + int(h * (sy + 0.05))], fill=(245, 248, 250))
    # polling station: white hut, blue roof, Indian flag
    hx, hy = x + int(w * 0.08), y + int(h * 0.62)
    d.rectangle([hx, hy, hx + int(w * 0.22), hy + int(h * 0.24)], fill=(245, 245, 240))
    d.polygon([(hx - 4, hy), (hx + int(w * 0.11), hy - int(h * 0.1)),
               (hx + int(w * 0.22) + 4, hy)], fill=(40, 90, 160))
    d.rectangle([hx + int(w * 0.09), hy + int(h * 0.12), hx + int(w * 0.13), hy + int(h * 0.24)],
                fill=(90, 60, 40))
    # hut windows
    d.rectangle([hx + 3, hy + 6, hx + 9, hy + 12], fill=(150, 180, 210))
    d.rectangle([hx + int(w * 0.22) - 9, hy + 6, hx + int(w * 0.22) - 3, hy + 12],
                fill=(150, 180, 210))
    fx = hx + int(w * 0.26)
    d.line([fx, hy - int(h * 0.2), fx, hy], fill=(80, 80, 80), width=2)
    d.rectangle([fx, hy - int(h * 0.2), fx + 16, hy - int(h * 0.16)], fill=(255, 153, 51))
    d.rectangle([fx, hy - int(h * 0.16), fx + 16, hy - int(h * 0.12)], fill=(255, 255, 255))
    d.rectangle([fx, hy - int(h * 0.12), fx + 16, hy - int(h * 0.08)], fill=(19, 136, 8))
    # small white stupa between the hut flag and the queue
    sx0 = x + int(w * 0.36)
    d.rectangle([sx0, y + int(h * 0.74), sx0 + 12, y + int(h * 0.78)], fill=(245, 245, 240))
    d.ellipse([sx0, y + int(h * 0.66), sx0 + 12, y + int(h * 0.76)], fill=(250, 250, 245))
    d.line([sx0 + 6, y + int(h * 0.66), sx0 + 6, y + int(h * 0.56)], fill=(150, 120, 60),
           width=2)
    d.ellipse([sx0 + 4, y + int(h * 0.54), sx0 + 8, y + int(h * 0.58)], fill=(220, 180, 60))
    # voters queue (a child at the end)
    for i, (vx, shirt) in enumerate([(0.48, (180, 60, 50)), (0.62, (40, 90, 160)),
                                     (0.76, (220, 160, 40)), (0.88, (60, 140, 80))]):
        person(d, x + int(w * vx), y + int(h * 0.66), int(h * 0.26), shirt)
    person(d, x + int(w * 0.94), y + int(h * 0.72), int(h * 0.18), (150, 80, 160))


def scene_azores(d, x, y, w, h):
    # ROUND 6: brighter storm sky (grey-blue, not dark) + FIX: the
    # top-right cloud was CUT at the right edge (measured max x=149)
    # and the blue car sat only 6px from it - clouds and cars pulled
    # inside with clear margins; rain streaks start below the top-left
    # badge. More detail: a second house, a bent tree, a street lamp,
    # lit windows, floating debris (plank + barrel).
    vgrad(d, x, y, w, h, (128, 138, 152), (168, 176, 186))
    # dark storm clouds (all fully inside the frame)
    for cx, cy, cw in [(0.2, 0.1, 0.35), (0.55, 0.06, 0.4), (0.68, 0.1, 0.26)]:
        d.ellipse([x + int(w * cx), y + int(h * cy), x + int(w * (cx + cw)), y + int(h * (cy + 0.18))],
                  fill=(96, 104, 116))
    # rain streaks (start below the top-left number badge)
    for i in range(14):
        rx = x + int(w * (0.05 + i * 0.07))
        ry = y + int(h * (0.34 + (i % 4) * 0.06))
        d.line([rx, ry, rx - 5, ry + 12], fill=(200, 210, 220), width=1)
    # houses on the left bank
    d.rectangle([x + int(w * 0.04), y + int(h * 0.42), x + int(w * 0.2), y + int(h * 0.6)],
                fill=(210, 200, 170))
    d.polygon([(x + int(w * 0.03), y + int(h * 0.42)), (x + int(w * 0.12), y + int(h * 0.34)),
               (x + int(w * 0.21), y + int(h * 0.42))], fill=(170, 60, 50))
    # lit windows on the first house
    d.rectangle([x + int(w * 0.08), y + int(h * 0.48), x + int(w * 0.11), y + int(h * 0.54)],
                fill=(250, 220, 130))
    d.rectangle([x + int(w * 0.15), y + int(h * 0.48), x + int(w * 0.18), y + int(h * 0.54)],
                fill=(250, 220, 130))
    # second house behind (smaller, right of the first)
    d.rectangle([x + int(w * 0.24), y + int(h * 0.46), x + int(w * 0.34), y + int(h * 0.6)],
                fill=(190, 180, 150))
    d.polygon([(x + int(w * 0.23), y + int(h * 0.46)), (x + int(w * 0.29), y + int(h * 0.4)),
               (x + int(w * 0.35), y + int(h * 0.46))], fill=(140, 50, 45))
    # street lamp between the houses
    d.line([x + int(w * 0.22), y + int(h * 0.3), x + int(w * 0.22), y + int(h * 0.6)],
           fill=(70, 70, 75), width=2)
    d.ellipse([x + int(w * 0.22) - 3, y + int(h * 0.28) - 3, x + int(w * 0.22) + 3,
               y + int(h * 0.28) + 3], fill=(255, 240, 160))
    # bent tree between the houses and the cars
    d.line([x + int(w * 0.37), y + int(h * 0.6), x + int(w * 0.4), y + int(h * 0.42)],
           fill=(90, 70, 50), width=3)
    d.ellipse([x + int(w * 0.38), y + int(h * 0.36), x + int(w * 0.44), y + int(h * 0.44)],
              fill=(60, 110, 60))
    # flood water covering the street
    d.rectangle([x, y + int(h * 0.58), x + w, y + h], fill=(112, 148, 182))
    for i in range(6):
        d.line([x + int(w * (0.1 + i * 0.15)), y + int(h * (0.66 + (i % 3) * 0.09)),
                x + int(w * (0.2 + i * 0.15)), y + int(h * (0.66 + (i % 3) * 0.09))],
               fill=(170, 200, 225), width=1)
    # floating debris: a plank and a barrel
    d.rectangle([x + int(w * 0.08), y + int(h * 0.68), x + int(w * 0.2), y + int(h * 0.71)],
                fill=(150, 110, 70))
    d.ellipse([x + int(w * 0.86), y + int(h * 0.78), x + int(w * 0.92), y + int(h * 0.86)],
              fill=(120, 60, 40))
    # car 1 half-submerged: body above the waterline, wheels under water.
    # Cars pulled left in round 6 (car 2 ended only 6px from the right
    # edge; now both have a clear margin).
    cx, cy = x + int(w * 0.34), y + int(h * 0.58)
    cw1 = int(w * 0.32)
    d.rectangle([cx, cy + 2, cx + cw1, cy + 16], fill=(180, 50, 45))
    d.polygon([(cx + int(cw1 * 0.15), cy + 2), (cx + int(cw1 * 0.31), cy - 12),
               (cx + int(cw1 * 0.69), cy - 12), (cx + int(cw1 * 0.82), cy + 2)],
              fill=(180, 50, 45))
    d.polygon([(cx + int(cw1 * 0.33), cy - 10), (cx + int(cw1 * 0.46), cy - 10),
               (cx + int(cw1 * 0.46), cy), (cx + int(cw1 * 0.33), cy)],
              fill=(200, 220, 235))
    d.polygon([(cx + int(cw1 * 0.51), cy - 10), (cx + int(cw1 * 0.64), cy - 10),
               (cx + int(cw1 * 0.64), cy), (cx + int(cw1 * 0.51), cy)],
              fill=(200, 220, 235))
    d.ellipse([cx + int(cw1 * 0.15), cy + 8, cx + int(cw1 * 0.31), cy + 18],
              fill=(20, 20, 20))
    d.ellipse([cx + int(cw1 * 0.69), cy + 8, cx + int(cw1 * 0.85), cy + 18],
              fill=(20, 20, 20))
    # car 2, roof and windows only above water
    cx2 = x + int(w * 0.58)
    cw2 = int(w * 0.28)
    d.rectangle([cx2, cy + 6, cx2 + cw2, cy + 16], fill=(40, 90, 160))
    d.polygon([(cx2 + int(cw2 * 0.17), cy + 6), (cx2 + int(cw2 * 0.33), cy - 8),
               (cx2 + int(cw2 * 0.69), cy - 8), (cx2 + int(cw2 * 0.83), cy + 6)],
              fill=(40, 90, 160))
    d.polygon([(cx2 + int(cw2 * 0.36), cy - 6), (cx2 + int(cw2 * 0.67), cy - 6),
               (cx2 + int(cw2 * 0.67), cy + 4), (cx2 + int(cw2 * 0.36), cy + 4)],
              fill=(200, 220, 235))


def scene_cyprus(d, x, y, w, h):
    vgrad(d, x, y, w, h, (238, 228, 205), (214, 198, 164))
    # Northern Cyprus flag band on the wall: white, red stripes, red crescent + star
    d.rectangle([x, y + int(h * 0.08), x + w, y + int(h * 0.13)], fill=(200, 30, 40))
    d.rectangle([x, y + int(h * 0.13), x + w, y + int(h * 0.3)], fill=(255, 255, 255))
    d.ellipse([x + int(w * 0.42), y + int(h * 0.15), x + int(w * 0.52), y + int(h * 0.28)],
              fill=(200, 30, 40))
    d.ellipse([x + int(w * 0.44), y + int(h * 0.16), x + int(w * 0.53), y + int(h * 0.27)],
              fill=(255, 255, 255))
    stx, sty = x + int(w * 0.58), y + int(h * 0.215)
    d.polygon([(stx, sty - 5), (stx + 2, sty - 1), (stx + 6, sty - 1), (stx + 3, sty + 2),
               (stx + 4, sty + 6), (stx, sty + 3), (stx - 4, sty + 6), (stx - 3, sty + 2),
               (stx - 6, sty - 1), (stx - 2, sty - 1)], fill=(200, 30, 40))
    d.rectangle([x, y + int(h * 0.3), x + w, y + int(h * 0.35)], fill=(200, 30, 40))
    # voting booth with blue curtain folds
    bx, by = x + int(w * 0.1), y + int(h * 0.42)
    d.rectangle([bx, by, bx + int(w * 0.3), by + int(h * 0.42)], fill=(245, 245, 240),
                outline=(150, 150, 140), width=1)
    for i in range(5):
        shade = (50, 90, 170) if i % 2 == 0 else (70, 115, 195)
        d.rectangle([bx + 4 + i * int(w * 0.06), by + 4,
                     bx + 4 + (i + 1) * int(w * 0.06), by + int(h * 0.2)], fill=shade)
    # ballot box
    bxx = x + int(w * 0.58)
    d.rectangle([bxx, y + int(h * 0.5), bxx + int(w * 0.2), y + int(h * 0.84)],
                fill=(250, 250, 245), outline=(120, 120, 110), width=1)
    d.rectangle([bxx + int(w * 0.06), y + int(h * 0.48), bxx + int(w * 0.14), y + int(h * 0.5)],
                fill=(40, 40, 40))
    d.rectangle([bxx + 4, y + int(h * 0.6), bxx + int(w * 0.2) - 4, y + int(h * 0.66)],
                fill=(200, 30, 40))
    # second voter waiting between the booth and the ballot box
    person(d, x + int(w * 0.5), y + int(h * 0.5), int(h * 0.3), (40, 90, 160))
    d.rectangle([x + int(w * 0.56), y + int(h * 0.5), x + int(w * 0.6), y + int(h * 0.56)],
                fill=(255, 255, 255), outline=(150, 150, 140), width=1)
    # voter dropping a ballot
    person(d, x + int(w * 0.86), y + int(h * 0.42), int(h * 0.34), (60, 120, 70))
    d.rectangle([x + int(w * 0.8), y + int(h * 0.42), x + int(w * 0.84), y + int(h * 0.48)],
                fill=(255, 255, 255), outline=(150, 150, 140), width=1)
    # potted plant at the far right
    d.rectangle([x + int(w * 0.94), y + int(h * 0.72), x + int(w * 0.99), y + int(h * 0.84)],
                fill=(170, 90, 50))
    d.ellipse([x + int(w * 0.93), y + int(h * 0.6), x + int(w * 0.97), y + int(h * 0.72)],
              fill=(60, 120, 60))
    d.ellipse([x + int(w * 0.96), y + int(h * 0.64), x + w - 1, y + int(h * 0.74)],
              fill=(70, 140, 70))
    # floor with tile lines
    d.rectangle([x, y + int(h * 0.86), x + w, y + h], fill=(140, 120, 95))
    for tx in [0.25, 0.5, 0.75]:
        d.line([x + int(w * tx), y + int(h * 0.88), x + int(w * tx), y + h],
               fill=(120, 100, 75), width=1)
    d.line([x, y + int(h * 0.93), x + w, y + int(h * 0.93)], fill=(120, 100, 75), width=1)


def scene_bondi(d, x, y, w, h):
    # ROUND 6: more detail - a bigger crowd (12 figures, 3 rows),
    # performers on the stage, a beach umbrella, a surfboard stuck in
    # the sand, wave whitecaps, sunset cloud streaks.
    vgrad(d, x, y, w, int(h * 0.5), (250, 150, 80), (120, 60, 130))
    vgrad(d, x, y + int(h * 0.5), w, int(h * 0.22), (80, 100, 160), (56, 78, 140))
    # sunset cloud streaks
    for cx, cy, cw in [(0.05, 0.1, 0.2), (0.4, 0.06, 0.22), (0.78, 0.12, 0.16)]:
        d.ellipse([x + int(w * cx), y + int(h * cy), x + int(w * (cx + cw)),
                   y + int(h * (cy + 0.05))], fill=(250, 170, 110))
    # sun setting over the sea
    d.ellipse([x + int(w * 0.68), y + int(h * 0.2), x + int(w * 0.8), y + int(h * 0.46)],
              fill=(255, 210, 120))
    # wave whitecaps
    for wx, wy in [(0.1, 0.55), (0.35, 0.6), (0.6, 0.55), (0.68, 0.63)]:
        d.arc([x + int(w * wx), y + int(h * wy), x + int(w * wx) + 18, y + int(h * wy) + 6],
              200, 340, fill=(255, 255, 255), width=2)
    # sand
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(232, 205, 150))
    # stage with lights (right)
    sx = x + int(w * 0.8)
    d.rectangle([sx, y + int(h * 0.52), sx + int(w * 0.16), y + int(h * 0.72)], fill=(40, 40, 60))
    d.polygon([(sx, y + int(h * 0.52)), (sx + int(w * 0.08), y + int(h * 0.4)),
               (sx + int(w * 0.16), y + int(h * 0.52))], fill=(30, 30, 50))
    for lx in [0.82, 0.88, 0.94]:
        d.ellipse([x + int(w * lx) - 3, y + int(h * 0.46) - 3, x + int(w * lx) + 3,
                   y + int(h * 0.46) + 3], fill=(255, 240, 160))
    # performers on the stage
    person(d, sx + int(w * 0.04), y + int(h * 0.56), int(h * 0.12), (220, 60, 60))
    person(d, sx + int(w * 0.1), y + int(h * 0.56), int(h * 0.12), (40, 120, 200))
    # beach umbrella + surfboard stuck in the sand
    d.line([x + int(w * 0.68), y + int(h * 0.66), x + int(w * 0.68), y + int(h * 0.86)],
           fill=(120, 90, 60), width=2)
    d.pieslice([x + int(w * 0.63), y + int(h * 0.6), x + int(w * 0.73), y + int(h * 0.7)],
               180, 360, fill=(220, 60, 60))
    d.polygon([(x + int(w * 0.72), y + h), (x + int(w * 0.74), y + h),
               (x + int(w * 0.77), y + int(h * 0.62)), (x + int(w * 0.75), y + int(h * 0.62))],
              fill=(255, 200, 80))
    # crowd with candles (12 figures, 3 rows)
    shirts = [(180, 60, 50), (40, 90, 160), (60, 140, 80), (200, 160, 40),
              (150, 80, 160), (60, 120, 140)]
    for i in range(12):
        cx = x + int(w * (0.08 + (i % 4) * 0.15))
        cy = y + int(h * (0.72 + (i // 4) * 0.08))
        person(d, cx, cy, int(h * 0.12), shirts[i % len(shirts)])
        d.ellipse([cx + 8, cy + 4, cx + 11, cy + 7], fill=(255, 220, 100))


def scene_f1(d, x, y, w, h):
    # ROUND 6: brighter dusk (purple-orange, not near-black) + more
    # detail: a third car, halos / front wings / helmets on the cars,
    # kerb stripes, tyre stacks, a second row of spectators.
    # Floodlights moved so the left head clears the new top-left badge
    # (was 0.15w, inside the badge circle); speed lines clamped inside
    # the left edge (round 5 ran 3px past it).
    vgrad(d, x, y, w, h, (58, 52, 104), (130, 96, 120))
    # floodlight glare: bright heads on thin poles, faint narrow cones
    for lx in [0.28, 0.55, 0.82]:
        d.line([x + int(w * lx), y + int(h * 0.1), x + int(w * lx), y + int(h * 0.42)],
               fill=(120, 120, 130), width=2)
        d.ellipse([x + int(w * lx) - 5, y + int(h * 0.08) - 5, x + int(w * lx) + 5,
                   y + int(h * 0.08) + 5], fill=(255, 250, 220))
        d.polygon([(x + int(w * lx) - 3, y + int(h * 0.1)), (x + int(w * (lx - 0.02)), y + int(h * 0.42)),
                   (x + int(w * (lx + 0.02)), y + int(h * 0.42))], fill=(200, 200, 170))
    # grandstand hint
    d.rectangle([x, y + int(h * 0.42), x + w, y + int(h * 0.58)], fill=(78, 80, 112))
    for i in range(16):
        d.ellipse([x + int(w * (0.03 + i * 0.06)), y + int(h * 0.46),
                   x + int(w * (0.03 + i * 0.06)) + 3, y + int(h * 0.46) + 3],
                  fill=(200, 200, 210))
    for i in range(14):
        d.ellipse([x + int(w * (0.06 + i * 0.065)), y + int(h * 0.52),
                   x + int(w * (0.06 + i * 0.065)) + 3, y + int(h * 0.52) + 3],
                  fill=(170, 170, 190))
    # track
    d.rectangle([x, y + int(h * 0.58), x + w, y + h], fill=(48, 48, 56))
    d.rectangle([x, y + int(h * 0.58), x + w, y + int(h * 0.62)], fill=(200, 40, 40))
    d.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.65)], fill=(255, 255, 255))
    # kerb stripes along the track bottom
    for i in range(10):
        col = (220, 40, 40) if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x + int(w * (i * 0.1)), y + int(h * 0.94),
                     x + int(w * ((i + 1) * 0.1)), y + h], fill=col)
    # tyre stacks at the track edge
    for tx in [0.06, 0.93]:
        for j in range(3):
            d.ellipse([x + int(w * tx), y + int(h * (0.66 + j * 0.04)),
                       x + int(w * tx) + 8, y + int(h * (0.66 + j * 0.04)) + 8],
                      fill=(20, 20, 22), outline=(60, 60, 70), width=1)
    # F1 cars
    for cx, col in [(0.18, (200, 30, 40)), (0.52, (30, 90, 200))]:
        carx, cary = x + int(w * cx), y + int(h * 0.72)
        d.rectangle([carx, cary - 6, carx + int(w * 0.2), cary + 2], fill=col)
        d.polygon([(carx + int(w * 0.06), cary - 6), (carx + int(w * 0.1), cary - 14),
                   (carx + int(w * 0.14), cary - 14), (carx + int(w * 0.16), cary - 6)],
                  fill=(20, 20, 24))
        # halo over the cockpit + driver helmet
        d.arc([carx + int(w * 0.08), cary - 16, carx + int(w * 0.15), cary - 6],
              180, 360, fill=(20, 20, 24), width=2)
        d.ellipse([carx + int(w * 0.11) - 2, cary - 13, carx + int(w * 0.11) + 2, cary - 9],
                  fill=(255, 220, 60))
        # front wing (right) + rear wing (left)
        d.rectangle([carx + int(w * 0.2) - 2, cary - 2, carx + int(w * 0.2) + 4, cary + 2],
                    fill=(20, 20, 24))
        d.rectangle([carx - 4, cary - 12, carx + 2, cary + 2], fill=(20, 20, 24))
        d.ellipse([carx + 6, cary - 2, carx + 18, cary + 10], fill=(12, 12, 12))
        d.ellipse([carx + int(w * 0.2) - 18, cary - 2, carx + int(w * 0.2) - 6, cary + 10],
                  fill=(12, 12, 12))
        # speed lines (clamped inside the left edge)
        for i in range(3):
            d.line([carx - 12 - i * 6, cary - 8 + i * 6, carx - 6 - i * 6, cary - 8 + i * 6],
                   fill=(255, 255, 255), width=1)
    # third car (distant, smaller, yellow)
    carx, cary = x + int(w * 0.78), y + int(h * 0.66)
    d.rectangle([carx, cary - 4, carx + int(w * 0.14), cary + 2], fill=(240, 200, 40))
    d.polygon([(carx + int(w * 0.04), cary - 4), (carx + int(w * 0.07), cary - 10),
               (carx + int(w * 0.1), cary - 10), (carx + int(w * 0.11), cary - 4)],
              fill=(20, 20, 24))
    d.ellipse([carx + 4, cary - 1, carx + 12, cary + 7], fill=(12, 12, 12))
    d.ellipse([carx + int(w * 0.14) - 12, cary - 1, carx + int(w * 0.14) - 4, cary + 7],
              fill=(12, 12, 12))


def scene_scs(d, x, y, w, h):
    # South China Sea: coast guard ship firing a water cannon at a smaller
    # Philippine vessel
    vgrad(d, x, y, w, int(h * 0.42), (198, 220, 236), (168, 198, 224))
    vgrad(d, x, y + int(h * 0.42), w, h - int(h * 0.42), (58, 118, 168), (28, 78, 128))
    # pale sun haze (0.60-0.70w, clear of the top-left badge)
    d.ellipse([x + int(w * 0.60), y + int(h * 0.06), x + int(w * 0.70), y + int(h * 0.26)],
              fill=(255, 244, 200))
    # birds
    for bx, by in [(0.28, 0.1), (0.36, 0.06)]:
        px, py = x + int(w * bx), y + int(h * by)
        d.line([px - 5, py, px, py - 3, px + 5, py], fill=(60, 70, 85), width=1)
    # coast guard ship (left): white hull, red/blue stripe, superstructure
    hx, hy = x + int(w * 0.04), y + int(h * 0.52)
    d.rectangle([hx, hy, hx + int(w * 0.46), hy + int(h * 0.16)], fill=(235, 235, 230))
    d.rectangle([hx, hy + int(h * 0.1), hx + int(w * 0.46), hy + int(h * 0.14)],
                fill=(200, 40, 40))
    d.rectangle([hx, hy + int(h * 0.14), hx + int(w * 0.46), hy + int(h * 0.16)],
                fill=(30, 80, 170))
    d.rectangle([hx + int(w * 0.1), hy - int(h * 0.16), hx + int(w * 0.3), hy],
                fill=(245, 245, 240))
    d.rectangle([hx + int(w * 0.14), hy - int(h * 0.12), hx + int(w * 0.26), hy - int(h * 0.06)],
                fill=(170, 200, 225))
    # bridge windows on the superstructure
    for i in range(4):
        d.rectangle([hx + int(w * (0.12 + i * 0.04)), hy - int(h * 0.14),
                     hx + int(w * (0.12 + i * 0.04)) + 4, hy - int(h * 0.08)],
                    fill=(40, 60, 90))
    d.line([hx + int(w * 0.34), hy - int(h * 0.3), hx + int(w * 0.34), hy - int(h * 0.14)],
           fill=(90, 90, 95), width=2)
    # radar bar on top of the mast
    d.rectangle([hx + int(w * 0.34) - 6, hy - int(h * 0.3), hx + int(w * 0.34) + 6,
                 hy - int(h * 0.28)], fill=(90, 90, 95))
    # orange lifeboat on the ship's side + bow wave
    d.ellipse([hx + int(w * 0.34), hy - int(h * 0.06), hx + int(w * 0.42), hy + int(h * 0.02)],
              fill=(240, 120, 40))
    d.line([hx, hy + int(h * 0.16), hx + int(w * 0.46), hy + int(h * 0.16)],
           fill=(220, 235, 245), width=2)
    # water cannon nozzle on the bow, jet arcing to the right
    nx, ny = hx + int(w * 0.44), hy - int(h * 0.04)
    d.ellipse([nx - 4, ny - 4, nx + 4, ny + 4], fill=(70, 70, 75))
    jet = []
    for i in range(9):
        t = i / 8.0
        jx = nx + int(t * w * 0.34)
        jy = ny - int((0.22 - (t - 0.45) ** 2 * 0.55) * h * 0.5) + int(t * t * h * 0.28)
        jet.append((jx, jy))
    d.line(jet, fill=(230, 242, 250), width=5)
    d.line(jet, fill=(255, 255, 255), width=2)
    # spray burst where the jet lands
    sx, sy = jet[-1]
    for ox, oy, r in [(-6, -4, 4), (2, -8, 5), (8, -2, 4), (0, 4, 3), (10, 4, 3)]:
        d.ellipse([sx + ox - r, sy + oy - r, sx + ox + r, sy + oy + r],
                  fill=(240, 248, 252))
    # Philippine vessel (right): smaller grey-white boat, cabin, flag
    vx, vy = x + int(w * 0.68), y + int(h * 0.6)
    d.rectangle([vx, vy, vx + int(w * 0.26), vy + int(h * 0.12)], fill=(215, 215, 205))
    d.rectangle([vx + int(w * 0.05), vy - int(h * 0.1), vx + int(w * 0.14), vy],
                fill=(240, 240, 235))
    d.rectangle([vx + int(w * 0.06), vy - int(h * 0.08), vx + int(w * 0.13), vy - int(h * 0.02)],
                fill=(150, 180, 210))
    d.line([vx + int(w * 0.2), vy - int(h * 0.18), vx + int(w * 0.2), vy - int(h * 0.08)],
           fill=(80, 80, 80), width=2)
    d.polygon([(vx + int(w * 0.2), vy - int(h * 0.18)), (vx + int(w * 0.2) + 10, vy - int(h * 0.15)),
               (vx + int(w * 0.2), vy - int(h * 0.12))], fill=(0, 90, 160))
    # cabin windows on the Philippine vessel + its wake
    d.rectangle([vx + int(w * 0.07), vy - int(h * 0.08), vx + int(w * 0.09), vy - int(h * 0.02)],
                fill=(40, 60, 90))
    d.rectangle([vx + int(w * 0.11), vy - int(h * 0.08), vx + int(w * 0.13), vy - int(h * 0.02)],
                fill=(40, 60, 90))
    d.line([vx, vy + int(h * 0.12), vx + int(w * 0.26), vy + int(h * 0.12)],
           fill=(220, 235, 245), width=2)
    # sun reflection on the water under the haze
    for i, ry in enumerate([0.55, 0.65, 0.75, 0.85]):
        d.line([x + int(w * (0.6 + i * 0.01)), y + int(h * ry),
                x + int(w * (0.68 + i * 0.01)), y + int(h * ry)],
               fill=(255, 244, 200), width=1)
    # waves
    for i in range(7):
        wx = x + int(w * (0.04 + i * 0.14))
        wy = y + int(h * (0.78 + (i % 3) * 0.06))
        d.arc([wx, wy, wx + 22, wy + 8], 200, 340, fill=(200, 225, 240), width=2)


def scene_wallstreet(d, x, y, w, h):
    # ROUND 6: brighter dusk sky (deep blue, not near-black) + more
    # detail: a striped flag, two rows of lit windows, people on the
    # steps, street lamps, a moon.
    # New York Stock Exchange at night: columned facade, big clock at 9pm,
    # glowing trading screens
    vgrad(d, x, y, w, h, (38, 48, 92), (72, 84, 130))
    for sx, sy in [(0.06, 0.08), (0.2, 0.05), (0.35, 0.1), (0.55, 0.06), (0.7, 0.09),
                   (0.86, 0.05), (0.94, 0.12), (0.45, 0.04), (0.12, 0.16)]:
        d.ellipse([x + int(w * sx) - 1, y + int(h * sy) - 1,
                   x + int(w * sx) + 1, y + int(h * sy) + 1], fill=(255, 255, 255))
    # moon (top-right, clear of the top-left badge)
    d.ellipse([x + int(w * 0.82), y + int(h * 0.06), x + int(w * 0.9), y + int(h * 0.22)],
              fill=(240, 238, 220))
    # facade: steps, columns, pediment
    d.rectangle([x + int(w * 0.06), y + int(h * 0.78), x + int(w * 0.94), y + int(h * 0.86)],
                fill=(150, 140, 120))
    d.rectangle([x + int(w * 0.1), y + int(h * 0.72), x + int(w * 0.9), y + int(h * 0.78)],
                fill=(170, 158, 132))
    d.polygon([(x + int(w * 0.12), y + int(h * 0.34)), (x + int(w * 0.5), y + int(h * 0.16)),
               (x + int(w * 0.88), y + int(h * 0.34))], fill=(205, 190, 152))
    for i in range(5):
        cx = x + int(w * (0.18 + i * 0.16))
        d.rectangle([cx, y + int(h * 0.34), cx + 7, y + int(h * 0.72)], fill=(222, 208, 172))
        d.rectangle([cx - 2, y + int(h * 0.32), cx + 9, y + int(h * 0.36)], fill=(210, 196, 160))
    d.rectangle([x + int(w * 0.12), y + int(h * 0.34), x + int(w * 0.88), y + int(h * 0.38)],
                fill=(196, 182, 146))
    # two rows of lit windows between the columns
    for i in range(4):
        wx = x + int(w * (0.26 + i * 0.16))
        d.rectangle([wx, y + int(h * 0.44), wx + 8, y + int(h * 0.6)], fill=(250, 215, 110))
        d.rectangle([wx, y + int(h * 0.64), wx + 8, y + int(h * 0.7)], fill=(250, 215, 110))
    # big clock on the pediment showing 9pm (hour hand at 9, minute at 12)
    ccx, ccy, cr = x + int(w * 0.5), y + int(h * 0.26), int(h * 0.11)
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(250, 248, 235),
              outline=(27, 42, 74), width=2)
    d.line([ccx, ccy, ccx - cr + 3, ccy], fill=(27, 42, 74), width=2)
    d.line([ccx, ccy, ccx, ccy - cr + 3], fill=(27, 42, 74), width=2)
    # striped flag above the pediment (red/white stripes, blue canton)
    d.line([x + int(w * 0.5), y + int(h * 0.02), x + int(w * 0.5), y + int(h * 0.15)],
           fill=(200, 200, 200), width=2)
    for j in range(7):
        col = (180, 40, 40) if j % 2 == 0 else (255, 255, 255)
        d.rectangle([x + int(w * 0.5), y + int(h * 0.02) + j,
                     x + int(w * 0.5) + 18, y + int(h * 0.02) + j + 1], fill=col)
    d.rectangle([x + int(w * 0.5), y + int(h * 0.02), x + int(w * 0.5) + 7,
                 y + int(h * 0.05)], fill=(40, 60, 140))
    # people on the steps
    person(d, x + int(w * 0.25), y + int(h * 0.74), int(h * 0.12), (180, 60, 50))
    person(d, x + int(w * 0.7), y + int(h * 0.74), int(h * 0.12), (40, 90, 160))
    # street lamps flanking the facade
    for lx in [0.03, 0.97]:
        d.line([x + int(w * lx), y + int(h * 0.5), x + int(w * lx), y + int(h * 0.86)],
               fill=(70, 70, 75), width=2)
        d.ellipse([x + int(w * lx) - 3, y + int(h * 0.48) - 3, x + int(w * lx) + 3,
                   y + int(h * 0.48) + 3], fill=(255, 240, 160))
    # trading screens along the bottom with green/red chart lines
    for i, (sx, up) in enumerate([(0.08, True), (0.3, False), (0.52, True), (0.74, True)]):
        sxx = x + int(w * sx)
        d.rectangle([sxx, y + int(h * 0.86), sxx + int(w * 0.16), y + h - 1],
                    fill=(20, 28, 44), outline=(80, 90, 110), width=1)
        col = (60, 200, 90) if up else (220, 70, 60)
        pts = [(sxx + 2 + j * 6, y + int(h * 0.86) + 8 - (j if up else -j) * 1)
               for j in range(5)]
        d.line(pts, fill=col, width=1)
        d.line([sxx + 2, y + h - 4, sxx + int(w * 0.16) - 2, y + h - 4],
               fill=(60, 70, 90), width=1)


# ---------------------------------------------------------------- map
NA = [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66), (-80, 73),
      (-75, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 38), (-80, 32),
      (-81, 26), (-90, 21), (-97, 16), (-94, 17), (-87, 13), (-83, 9), (-79, 9),
      (-92, 15), (-105, 20), (-110, 23), (-114, 28), (-120, 34), (-125, 40),
      (-124, 48), (-130, 55), (-150, 60), (-165, 60)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
      (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55),
      (-68, -50), (-65, -45), (-62, -41), (-58, -35), (-52, -32), (-48, -28),
      (-41, -23), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-53, 4),
      (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)]
EU = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (2, 51), (5, 53), (8, 57),
      (10, 59), (6, 62), (12, 66), (18, 70), (28, 71), (31, 68), (28, 65), (23, 60),
      (21, 55), (24, 58), (28, 59), (30, 60), (27, 60), (23, 58), (21, 54), (19, 54),
      (18, 50), (14, 45), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36)]
AF = [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28),
      (37, 22), (39, 18), (43, 12), (48, 11), (51, 12), (46, 5), (41, 0), (40, -5),
      (40, -12), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32), (15, -27),
      (12, -18), (9, -1), (9, 4), (4, 6), (-3, 5), (-8, 4), (-13, 8), (-17, 12),
      (-17, 15), (-16, 20), (-15, 25), (-13, 28), (-10, 31)]
AS = [(30, 36), (28, 41), (33, 42), (35, 44), (40, 44), (41, 47), (44, 46), (48, 44),
      (50, 46), (52, 47), (55, 51), (60, 55), (68, 58), (70, 62), (72, 68), (75, 72),
      (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
      (150, 70), (158, 66), (162, 60), (170, 66), (178, 65), (178, 62), (170, 60),
      (162, 62), (158, 60), (156, 52), (150, 59), (142, 55), (140, 50), (138, 46),
      (135, 43), (130, 42), (127, 40), (127, 35), (122, 38), (120, 32), (122, 28),
      (118, 25), (110, 20), (108, 15), (105, 10), (104, 9), (100, 7), (98, 10),
      (97, 16), (94, 17), (92, 21), (89, 22), (86, 20), (80, 15), (77, 8), (75, 12),
      (72, 20), (68, 23), (66, 25), (62, 25), (58, 25), (56, 26), (52, 26), (50, 29),
      (48, 30), (44, 29), (40, 31), (36, 36), (33, 36)]
AU = [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32), (132, -32),
      (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
      (150, -23), (146, -19), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13),
      (126, -14), (122, -17), (118, -20), (114, -22)]
GL = [(-58, 64), (-55, 60), (-52, 60), (-50, 64), (-45, 60), (-40, 60), (-32, 68),
      (-25, 70), (-20, 74), (-25, 76), (-35, 77), (-45, 75), (-55, 72), (-58, 70)]
CONTINENTS = [NA, SA, EU, AF, AS, AU, GL]
# (lon, lat, number, region, dx, dy) - offsets keep the crowded Middle East pins apart
PINS = [(56.5, 26.5, "1", "MIDDLE EAST", 0, 0), (35.2, 31.8, "2", "MIDDLE EAST", 0, 0),
        (34.5, 31.5, "3", "MIDDLE EAST", -13, 11), (-16.6, 13.4, "4", "AFRICA", 0, 0),
        (77.6, 34.2, "5", "ASIA", 0, 0), (-28.0, 38.5, "6", "EUROPE", 0, 0),
        (33.0, 35.2, "7", "EUROPE", 12, -12), (151.3, -33.9, "8", "OCEANIA", 0, 0),
        (54.4, 24.5, "9", "MIDDLE EAST", 14, 12),
        (115.0, 12.0, "10", "ASIA", 0, 0), (-74.0, 40.7, "11", "AMERICAS", 0, 0)]
MAP_X, MAP_Y, MAP_W, MAP_H = 28, 776, 336, 168
# Revision round 3: map back to 336x168 (round 2 had trimmed it to
# 336x132 to fit the DATE CHECK under it; the DATE CHECK is now a
# full-width strip at the page bottom, so the map is full size again).
# True equirectangular: ONE scale for both axes (no stretching).
# Longitude span is the continents themselves (-168 Alaska to 178
# Fiji/Russia = 346 deg); latitude is anchored so the southernmost
# point (Tierra del Fuego, -55) sits exactly on the bottom edge, and
# the northernmost (77) lands ~40px below the top edge (the box is
# taller than the continents' latitude span, so the top is ocean -
# the ocean at the edges is trimmed, the continents are whole).
MAP_LON0 = -168.0
MAP_LAT_BOT = -55.0
MAP_SCALE = MAP_W / 346.0  # px per degree, same for lon and lat


def project(lon, lat):
    return (MAP_X + (lon - MAP_LON0) * MAP_SCALE,
            MAP_Y + MAP_H - (lat - MAP_LAT_BOT) * MAP_SCALE)


def draw_map(d):
    # No "WORLD MAP" label inside the ocean any more - the panel above it
    # carries the "Where it happened" title. Pins r=9, 11pt numbers.
    d.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=OCEAN,
                outline=NAVY, width=2)
    for poly in CONTINENTS:
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND)
    for lon, lat, num, reg, dx, dy in PINS:
        tx, ty = project(lon, lat)
        cx, cy = tx + dx, ty + dy
        if dx or dy:
            d.line([tx, ty, cx, cy], fill=REGION[reg], width=1)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=REGION[reg], outline=WHITE, width=2)
        d.text((cx, cy), num, font=F(SANS_B, 11), fill=WHITE, anchor="mm")


def draw_legend(d):
    # continent legend below the map, left column (2 rows of 3, same
    # colours as the map pins). Map ends at MAP_Y + MAP_H = 944; rows
    # at 952 and 966 (round 4: 8px gap below the map so the legend does
    # not stick to it; was 944/958, zero gap). Second row ends ~980,
    # still inside the bottom panel (ends y988). DATE CHECK is a
    # full-width strip at the page bottom now, not under the map.
    entries = ["ASIA", "EUROPE", "AFRICA", "AMERICAS", "OCEANIA", "MIDDLE EAST"]
    fnt = F(SANS, 11)
    for ri, row in enumerate([entries[:3], entries[3:]]):
        x = MAP_X + 2
        yy = MAP_Y + MAP_H + 8 + ri * 14
        for name in row:
            d.ellipse([x, yy + 2, x + 8, yy + 10], fill=REGION[name])
            d.text((x + 12, yy), name, font=fnt, fill=NAVY)
            x += 12 + int(d.textlength(name, font=fnt)) + 14


def why_block(d, x, y, why, fnt_b, fnt_r, max_w, leading, max_lines=2):
    # "WHY IT MATTERS " in bold navy, then the WHY text in regular muted,
    # flowing across lines (ref 2/3 style). Returns the y after the last line.
    tokens = [("WHY IT MATTERS ", fnt_b, NAVY)]
    for w in why.split():
        tokens.append((w + " ", fnt_r, MUTED))
    lines = [[]]
    cur_w = 0
    for txt, fnt, col in tokens:
        w = d.textlength(txt, font=fnt)
        if cur_w + w > max_w and lines[-1]:
            lines.append([])
            cur_w = 0
        lines[-1].append((txt, fnt, col))
        cur_w += w
    for ln in lines[:max_lines]:
        cx = x
        for txt, fnt, col in ln:
            d.text((cx, y), txt, font=fnt, fill=col)
            cx += d.textlength(txt, font=fnt)
        y += leading
    return y


# ---------------------------------------------------------------- cards
def hero1_card(d, x, y, w, h, s):
    # Hero #1, BIG and dominant (horizontal, Berita 5 style): scene on
    # the LEFT (~400px wide), text column on the RIGHT. The scene is
    # fully visible - the number badge sits in the TOP-LEFT corner of
    # the scene (round 6: moved from top-right; CONTINENT-coloured
    # like the map pins, white number, 44px circle). The tag pill sits
    # at the top-right of the TEXT area (same row as the region label),
    # and the red banner is a red bold text line sharing the BOTTOM row
    # with the "6 Dec . source" footer (right-aligned), exactly like
    # the small cards (round 4: footer moves from bottom-left to
    # bottom-right). ROUND 6 text: 22pt title (measured 532px < 574px,
    # 1 line), 13pt sub, 12pt WHY, 11pt label - bigger letters to fill
    # the card (Sari: "gedein aja lagi hurufnya"); vertical gaps even
    # (~5-6px between every row). Footer "6 Dec . source" near-black
    # INK 10pt, pinned to the card bottom.
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=NAVY, width=2)
    sw, sh = 400, h - 2
    s["scene"](d, x + 1, y + 1, sw, sh)
    bx, by, br = x + 1 + 22, y + 1 + 22, 22
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=REGION[s["region"]],
              outline=WHITE, width=2)
    d.text((bx, by), s["num"].lstrip("#"), font=F(SERIF, 28), fill=WHITE, anchor="mm")
    tx = x + 410
    tw = w - 410 - 8
    yy = y + 10
    d.text((tx, yy), s["num"] + "  " + s["region"] + " \u00b7 " + s["field"],
           font=F(SANS_B, 11), fill=REGION[s["region"]])
    tag_pill(d, tx + tw, y + 8, s["tag"])
    yy += 19
    yy = block(d, tx, yy, s["title"], F(SERIF, 22), NAVY, tw, 26, max_lines=2)
    yy += 6
    yy = block(d, tx, yy, s["sub"], F(SANS, 13), INK, tw, 16, max_lines=1)
    yy += 6
    yy = why_block(d, tx, yy, s["why"], F(SANS_B, 12), F(SANS, 12), tw, 15,
                   max_lines=2)
    # banner + footer share the bottom row (round 4, like the small
    # cards): banner red bold left, footer near-black 10pt right-aligned.
    d.text((tx, y + h - 14), s["banner"], font=F(SANS_B, 11), fill=(178, 34, 34))
    d.text((tx + tw, y + h - 13), "6 Dec \u00b7 " + s["src"], font=F(SANS, 10),
           fill=INK, anchor="ra")


def horiz_card(d, x, y, w, h, s, scene_w):
    # Horizontal small card (#2-#11, Berita 5 style): scene on the LEFT
    # (~150px wide), text on the RIGHT. The scene is fully visible -
    # the number badge sits in the TOP-LEFT corner of the scene
    # (round 6: moved from top-right; EVERY card gets one,
    # CONTINENT-coloured like the map pins, white number, 28px
    # circle). The tag pill sits at the top-right of the TEXT area
    # (same row as the region label); the red banner text is a red
    # bold line sharing the bottom row with the "6 Dec . source"
    # footer (right-aligned). NO WHY on the small cards (WHY lives only
    # on hero #1 - round 2, Option 3).
    # ROUND 6 letter sizes (Sari: "gedein aja lagi hurufnya" - bigger
    # letters where there is room, gaps tightened to ~3-5px): the title
    # is wrapped first (manual "\n" breaks respected). 1-line titles
    # get 18pt title / 13pt sub / 11pt label + banner (measured: every
    # 1-line title stays 1 line at 18pt, 249-306px < 325px; every sub
    # fits at 13pt, max 307px). 2-line titles keep 15pt title / 12pt
    # sub / 10pt label + banner - no room to grow without cramping or
    # touching the pill. The title y is chosen so it clears the tag
    # pill AND the gaps stay even: title at y+20 if its first line
    # ends 2px short of the pill's left edge, else y+24. Then the
    # spare vertical space is spread EVENLY over the gaps
    # (label->title, title->sub, sub->banner). Banner/footer stay
    # pinned to the card bottom. Footer "6 Dec . source" near-black INK
    # 10pt (round 4), right-aligned, bottom row with the red banner.
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=(180, 180, 170), width=1)
    s["scene"](d, x + 1, y + 1, scene_w, h - 2)
    # number badge, top-left corner of the scene, continent colour
    bx, by, br = x + 1 + 14, y + 1 + 14, 14
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=REGION[s["region"]],
              outline=WHITE, width=2)
    d.text((bx, by), s["num"].lstrip("#"), font=F(SERIF, 18), fill=WHITE, anchor="mm")
    tx = x + 1 + scene_w + 8
    tw = w - 1 - scene_w - 8 - 8
    # --- sizes: wrap at 15pt for the natural line count, then grow
    # 1-line titles to 18pt (re-wrap to confirm they stay 1 line).
    tlines = wrap(d, s["title"], F(SERIF, 15), tw)[:2]
    n_title = len(tlines)
    if n_title == 1:
        t18 = wrap(d, s["title"], F(SERIF, 18), tw)[:2]
        if len(t18) == 1:
            title_fnt, title_lead = F(SERIF, 18), 21
            sub_fnt, sub_lead = F(SANS_B, 13), 16
            lab_fnt, ban_fnt = F(SANS_B, 11), F(SANS_B, 11)
            lab_h = ban_h = 14
            tlines = t18
        else:  # fallback: 16pt if 18pt would wrap to 2 lines
            title_fnt, title_lead = F(SERIF, 16), 19
            sub_fnt, sub_lead = F(SANS_B, 12), 14
            lab_fnt, ban_fnt = F(SANS_B, 11), F(SANS_B, 11)
            lab_h = ban_h = 14
            tlines = wrap(d, s["title"], F(SERIF, 16), tw)[:2]
            n_title = len(tlines)
    else:
        title_fnt, title_lead = F(SERIF, 15), 17
        sub_fnt, sub_lead = F(SANS_B, 12), 14
        lab_fnt, ban_fnt = F(SANS_B, 10), F(SANS_B, 10)
        lab_h = ban_h = 13
    d.text((tx, y + 5), s["num"] + "  " + s["region"] + " \u00b7 " + s["field"],
           font=lab_fnt, fill=REGION[s["region"]])
    tag_pill(d, tx + tw, y + 4, s["tag"])
    # --- title: pick y by pill clearance, then even gaps
    first_w = d.textlength(tlines[0], font=title_fnt) if tlines else 0
    pill_w = d.textlength(s["tag"], font=F(SANS_B, 10)) + 12
    pill_left = tw - pill_w  # pill left edge, relative to tx
    min_ty = y + 20 if first_w <= pill_left - 2 else y + 24
    # --- even gaps: span label top (y+5) to banner bottom (y+h-1);
    # content = label + title n*lead + sub + banner.
    span = (y + h - 1) - (y + 5)
    content = lab_h + n_title * title_lead + sub_lead + ban_h
    gaps = span - content
    g1 = gaps // 3
    rem = gaps - g1 * 3
    g2 = g1 + (1 if rem >= 2 else 0)
    g3 = g1 + (1 if rem >= 1 else 0)
    title_y = y + 5 + lab_h + g1
    if title_y < min_ty:
        # pill clearance wins: title at min_ty, re-split the rest evenly
        title_y = min_ty
        rest = (y + h - 14) - (title_y + n_title * title_lead) - sub_lead
        g2 = rest // 2
        g3 = rest - g2
    yy = title_y
    for ln in tlines:
        d.text((tx, yy), ln, font=title_fnt, fill=NAVY)
        yy += title_lead
    block(d, tx, yy + g2, s["sub"], sub_fnt, INK, tw, sub_lead, max_lines=1)
    d.text((tx, y + h - 14), s["banner"], font=ban_fnt, fill=(178, 34, 34))
    d.text((tx + tw, y + h - 13), "6 Dec \u00b7 " + s["src"], font=F(SANS, 10),
           fill=INK, anchor="ra")


# ---------------------------------------------------------------- data
HEROES = [
    {"num": "#1", "region": "MIDDLE EAST", "field": "SHIPPING", "tag": "CLAIM",
     "title": "Five tankers ablaze in Hormuz, Iran claims",
     "sub": "IRGC: explosions on 'unauthorised routes'.",
     "why": "A fifth of world oil sails here.", "src": "AP", "scene": scene_hormuz,
     "banner": "5 TANKERS ABLAZE"},
    {"num": "#2", "region": "MIDDLE EAST", "field": "POLITICS", "tag": "CONFIRMED",
     "title": "Eisenkot's midnight deadline\nto form the government",
     "sub": "48 seats, needs 61. Yashar 27 = Likud 27.",
     "why": "Could end Netanyahu's long rule.", "src": "Multiple outlets",
     "scene": scene_knesset, "banner": "48 SEATS \u00b7 NEEDS 61"},
    {"num": "#3", "region": "MIDDLE EAST", "field": "WAR", "tag": "CONFIRMED",
     "title": "Gaza: Hamas chief killed in\novernight strike",
     "sub": "Nafez Sabih, Qassam head. 4 killed, 9 hurt.",
     "why": "Tests the US-brokered ceasefire.", "src": "Reuters", "scene": scene_gaza,
     "banner": "HAMAS CHIEF KILLED"},
]
SMALLS = [
    {"num": "#4", "region": "AFRICA", "field": "ELECTION", "tag": "CONFIRMED",
     "title": "Gambia counts, Barrow leads", "sub": "IEC yet to declare a winner.",
     "why": "Decides a third term.", "src": "IEC", "scene": scene_gambia,
     "banner": "BARROW LEADS"},
    {"num": "#5", "region": "ASIA", "field": "ELECTION", "tag": "CONFIRMED",
     "title": "Congress sweeps Ladakh polls", "sub": "49 of 87 seats; BJP 20.",
     "why": "Congress takes the hill council.", "src": "Dainik", "scene": scene_ladakh,
     "banner": "49 OF 87 SEATS"},
    {"num": "#6", "region": "EUROPE", "field": "WEATHER", "tag": "CONFIRMED",
     "title": "Azores floods sweep cars", "sub": "102 incidents, 13 hurt.",
     "why": "Worst flooding on Sao Miguel in years.", "src": "Al Jazeera",
     "scene": scene_azores, "banner": "102 INCIDENTS"},
    {"num": "#7", "region": "EUROPE", "field": "ELECTION", "tag": "CONFIRMED",
     "title": "Northern Cyprus votes twice", "sub": "227,642 voters.",
     "why": "First dual election for parliament and councils.",
     "src": "Multiple outlets", "scene": scene_cyprus, "banner": "227,642 VOTERS"},
    {"num": "#8", "region": "OCEANIA", "field": "FAITH", "tag": "CONFIRMED",
     "title": "Bondi: 15,000 gather as one", "sub": "Hanukkah concert at Bondi Beach.",
     "why": "15,000 gather for Hanukkah at Bondi.", "src": "Sky News",
     "scene": scene_bondi, "banner": "15,000 GATHER"},
    {"num": "#9", "region": "MIDDLE EAST", "field": "FORMULA 1", "tag": "SCHEDULED",
     "title": "F1 finale: Hadjar on pole", "sub": "Lights out 13:00 UTC, 58 laps.",
     "why": "Title decider at Yas Marina.", "src": "F1", "scene": scene_f1,
     "banner": "HADJAR ON POLE"},
    {"num": "#10", "region": "ASIA", "field": "DIPLOMACY", "tag": "CONFIRMED",
     "title": "US rebukes China over\nwater cannon",
     "sub": "US condemns water-cannon attack.",
     "why": "The rebuke, not the incident, is today's news.", "src": "US Embassy",
     "scene": scene_scs, "banner": "US REBUKES CHINA"},
    {"num": "#11", "region": "AMERICAS", "field": "MARKETS", "tag": "CONFIRMED",
     "title": "Wall Street goes 23 hours", "sub": "9pm ET Sunday, 5 days a week.",
     "why": "US stocks trade almost around the clock.", "src": "Nasdaq",
     "scene": scene_wallstreet, "banner": "23 HOURS"},
]
# Tail items with short sources (from references/research-v2-06dec.md -
# STORIES.md itself lists no per-item tail sources; these are the outlets
# named in the research pass for each item, shortened to fit the column).
TAIL = [
    (12, "Gukesh must win Game 10", "FIDE"), (13, "Doha Forum, day 2", "Doha Forum"),
    (14, "Ukraine: 117 drones downed", "Ukr AF"), (15, "Russia claims 417 downed", "TASS"),
    (16, "Bondi airspace shut", "CASA"), (17, "Bondi security tight", "ASIO"),
    (18, "Malang market kills 2", "AP"), (19, "Japan M4.6 near Amami", "JMA"),
    (20, "Fukuoka marathon cancelled", "FNN"), (21, "Australia bakes above 40C", "BoM"),
    (22, "7 states to ratify quota", "Indian press"),
    (23, "Hezbollah backers block roads", "Reuters"),
    (24, "Storms sweep the South", "NWS"), (25, "F2: Dunne is champion", "racingnews365"),
    (26, "Leh: Congress wins 20/22", "webindia123"),
    (27, "Drass: Cong-NC wins 7", "jammunewsportal"),
    (28, "Kiang West: Darboe wins", "Star TV"), (29, "IEC declares Kombo East", "IEC"),
    (30, "UDP tally: Darboe leads", "UDP"), (31, "North London derby tonight", "PL"),
    (32, "Tyne-Wear derby returns", "PL"), (33, "Everton host Fulham", "PL"),
    (34, "Bilbao host Real Madrid", "LaLiga"), (35, "Snooker final: Trump v Wu", "BBC"),
    (36, "NFL Sunday: 12 games", "NFL"), (37, "Juventus v Udinese", "Serie A"),
    (38, "Schalke v Dortmund", "Bundesliga"), (39, "Genoa v Torino", "Serie A"),
    (40, "AC Milan v Parma", "Serie A"),
]


def build():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # masthead (round 2 order 1, unchanged): NAVY background, ALL text
    # WHITE (eyebrow, date "6", ticker text and bullet separators all
    # white); giant DATE title - "Sunday 6 December 2026" all white,
    # 40pt serif; top-right text (round 4): NO BOX at all (the red box
    # is removed) - the 4 lines stay top-right, RIGHT-ALIGNED (flush
    # right, ending x1008), WHITE, ALL BOLD: "40 STORIES" 15pt bold on
    # top, then "6 CONTINENTS" / "EVERY STORY DATED SUN 6 DEC" /
    # "TIMES UTC" all 12px BOLD below it; one-line ticker under the
    # date (white text, white separators). ROUND 6: the top-right
    # block is shifted LEFT 10px (right edge x998, not x1008) so it no
    # longer hugs the page's right edge/line. Masthead y8-88 (80px).
    d.rectangle([16, 8, 1008, 88], fill=NAVY)
    d.text((24, 10), "THE WORLD IN ONE DAY", font=F(SANS_B, 11), fill=WHITE)
    dx = 24
    d.text((dx, 24), "Sunday ", font=F(SERIF, 40), fill=WHITE)
    dx += d.textlength("Sunday ", font=F(SERIF, 40))
    d.text((dx, 24), "6", font=F(SERIF, 40), fill=WHITE)
    dx += d.textlength("6", font=F(SERIF, 40))
    d.text((dx, 24), " December 2026", font=F(SERIF, 40), fill=WHITE)
    d.text((998, 12), "40 STORIES", font=F(SANS_B, 15), fill=WHITE, anchor="ra")
    d.text((998, 31), "6 CONTINENTS", font=F(SANS_B, 12), fill=WHITE, anchor="ra")
    d.text((998, 43), "EVERY STORY DATED SUN 6 DEC", font=F(SANS_B, 12), fill=WHITE,
           anchor="ra")
    d.text((998, 55), "TIMES UTC", font=F(SANS_B, 12), fill=WHITE, anchor="ra")
    # ticker: white segments, white bullet separators
    _tx = 24
    _tf = F(SANS_B, 12)
    for _i, _seg in enumerate(["Five tankers ablaze in Hormuz",
                               "Eisenkot's midnight deadline",
                               "Gaza: Hamas chief killed",
                               "Gambia counts, Barrow leads"]):
        if _i:
            d.text((_tx, 72), " \u2022 ", font=_tf, fill=WHITE)
            _tx += d.textlength(" \u2022 ", font=_tf)
        d.text((_tx, 72), _seg, font=_tf, fill=WHITE)
        _tx += d.textlength(_seg, font=_tf)
    # IN NUMBERS row (round 2 order 2, unchanged): 20pt figures, 12pt
    # descriptions, "IN NUMBERS" label at the left, 6 slots evenly
    # distributed across x124-1004, edge-to-edge. Row y90-134 (44px).
    d.rectangle([16, 90, 1008, 134], fill=CREAM, outline=NAVY, width=1)
    d.text((28, 105), "IN NUMBERS", font=F(SANS_B, 11), fill=NAVY)
    nums = [("5", "tankers ablaze"), ("48", "Eisenkot seats"),
            ("227,642", "N. Cyprus voters"), ("102", "Azores incidents"),
            ("23h", "Wall Street trading"), ("49", "Congress seats")]
    _step = (1004 - 124) / 6.0
    for i, (n, ds) in enumerate(nums):
        cx = int(124 + (i + 0.5) * _step)
        if i > 0:
            d.line([int(124 + i * _step), 96, int(124 + i * _step), 128],
                   fill=(200, 200, 190), width=1)
        d.text((cx, 105), n, font=F(SANS_B, 20), fill=NAVY, anchor="mm")
        d.text((cx, 120), ds, font=F(SANS, 12), fill=NAVY, anchor="mm")
    # UTC one-line strip (round 2 order 3): smaller, ~13pt, ALL WHITE
    # text (no gold). Plain dark navy strip, tightened to 24px tall
    # (round 3 trim, from 30px; text 13pt kept). Items JUSTIFIED
    # edge-to-edge: the "UTC" label starts at the left margin and the
    # last label ends at the right margin, the spare width spread evenly
    # into the 5 gaps (after "UTC" and after each of the first 4 items).
    # Strip y136-160 (24px).
    d.rectangle([16, 136, 1008, 160], fill=NAVY)
    _ut = F(SANS_B, 13)
    _ul = F(SANS, 13)
    _items = [("00:01", "Hormuz claim"), ("06:00", "N. Cyprus polls"),
              ("13:00", "F1 lights out"), ("14:00", "Chess Game 10"),
              ("21:59", "Eisenkot deadline")]
    _parts = []  # (text, font) in draw order, bullets included
    _parts.append(("UTC", _ut))
    for _i, (_t, _lab) in enumerate(_items):
        if _i:
            _parts.append((" \u2022 ", _ut))
        _parts.append((" " + _t + " ", _ut))
        _parts.append((_lab, _ul))
    _total = sum(d.textlength(_t, font=_f) for _t, _f in _parts)
    _extra = (1000 - 24) - _total
    _gaps = [_extra // 5] * 5
    _gaps[-1] += _extra - sum(_gaps)
    _ux = 24
    d.text((_ux, 141), "UTC", font=_ut, fill=WHITE)
    _ux += d.textlength("UTC", font=_ut) + _gaps[0]
    for _i, (_t, _lab) in enumerate(_items):
        if _i:
            d.text((_ux, 141), " \u2022 ", font=_ut, fill=WHITE)
            _ux += d.textlength(" \u2022 ", font=_ut)
        d.text((_ux, 141), " " + _t + " ", font=_ut, fill=WHITE)
        _ux += d.textlength(" " + _t + " ", font=_ut)
        d.text((_ux, 141), _lab, font=_ul, fill=WHITE)
        _ux += d.textlength(_lab, font=_ul)
        if _i < 4:
            _ux += _gaps[_i + 1]
    # hero #1: BIG and dominant, full width, horizontal (round 3):
    # scene left 400px, text right. y163-281 (118px).
    hero1_card(d, 16, 163, 992, 118, HEROES[0])
    # horizontal small cards #2-#11 (round 3, Berita 5 style): 2
    # columns x 5 rows, each 492x88, scene 150px on the left, text on
    # the right. Rows at y284, 374, 464, 554, 644 (90px pitch), grid
    # ends y732.
    cards = [HEROES[1], HEROES[2]] + SMALLS
    for i, s in enumerate(cards):
        cx = 16 + (i % 2) * 500
        cy = 284 + (i // 2) * 90
        horiz_card(d, cx, cy, 492, 88, s, 150)
    # bottom section (round 3): "Where it happened" map (left) +
    # "World briefs" list (right), ref 1 style but with a LIGHT list
    # background (Sari: "background listnya jangan gelap") - cream
    # panels, navy text. Panels y734-988 (254px). Map 336x168 (back to
    # full size now the DATE CHECK is a full-width strip at the page
    # bottom, not under the map); continent legend below it. List 12pt,
    # 15px leading (round 3 trim, from 18px), header 16pt.
    d.rectangle([16, 734, 376, 988], fill=CREAM, outline=NAVY, width=2)
    d.text((28, 738), "Where it happened", font=F(SERIF, 16), fill=NAVY)
    d.text((28, 760), "Numbered pins match the illustrated stories.",
           font=F(SANS, 10), fill=MUTED)
    draw_map(d)
    draw_legend(d)
    d.rectangle([392, 734, 1008, 988], fill=CREAM, outline=NAVY, width=2)
    d.text((408, 738), "World briefs", font=F(SERIF, 16), fill=NAVY)
    d.text((992, 742), "29 more dispatches", font=F(SANS, 10), fill=(166, 124, 28),
           anchor="ra")
    d.line([408, 758, 992, 758], fill=GOLD, width=2)
    d.line([698, 766, 698, 984], fill=(200, 200, 190), width=1)
    f_item = F(SANS, 12)
    f_num = F(SANS_B, 12)
    f_src = F(SANS, 9)
    for ci in range(2):
        x0 = 408 if ci == 0 else 706
        x1 = 690 if ci == 0 else 992
        chunk = TAIL[ci * 15:(ci + 1) * 15]
        yy = 762
        for j, (n, t, src) in enumerate(chunk):
            d.text((x0, yy), "#" + str(n), font=f_num, fill=NAVY)
            d.text((x0 + 30, yy), t, font=f_item, fill=INK)
            d.text((x1, yy + 1), src, font=f_src, fill=MUTED, anchor="ra")
            if j < len(chunk) - 1:
                d.line([x0, yy + 13, x1, yy + 13], fill=(200, 200, 190), width=1)
            yy += 15
    # DATE CHECK (round 3, Option A, like Berita 5): full-width strip
    # at the very bottom of the page. Pink strip, 1 line, 11pt bold;
    # footer line, 10pt, hyphens only, no "compiled 7 Dec" line.
    # NOTE: the footer wording is shortened in three spots so the
    # 10pt line fits the 992px width in one line (measured 1045px
    # unshortened): "govt/agency" -> "govt", "single source" ->
    # "1 source", "set for Sunday" -> "set for Sun". Same meaning.
    # ROUND 4: footer stays 10pt (Sari asked for bigger if possible).
    # 11pt measures 1062px vs 992px available (70px over); it cannot
    # fit on one line without cutting explanatory words, and 2 lines
    # would need ~13px from the map/list, which would hurt readability.
    # 10pt kept, wording unchanged.
    d.rectangle([16, 990, 1008, 1009], fill=(250, 220, 220),
                outline=(178, 34, 34), width=1)
    d.text((24, 993), "LEFT OUT, NOT 6 DEC: Sat Fort Hood execution - Reko Diq - MI6 600K claim - Fri Fujian tunnel fire",
           font=F(SANS_B, 11), fill=(178, 34, 34))
    d.text((24, 1010), "Every story happened or was first reported on Sun 6 Dec 2026. Scenes are drawn. CONFIRMED: 2+ outlets - OFFICIAL: govt - REPORTED: 1 source - CLAIM: unverified - SCHEDULED: set for Sun.",
           font=F(SANS, 10), fill=MUTED)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    img = build()
    img.save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
