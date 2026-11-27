#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up
Friday 27 November 2026 in six verified stories.

Drawn from scratch with Pillow primitives only: no photos, no network,
no external assets beyond the system DejaVu fonts. The render is fully
deterministic, so repeated runs write byte-identical output.

Run:  python3 draw.py   (writes entry.png beside this file)

Stories (each checked against at least two independent sources):
 1. Thanksgiving nor'easter batters the US East Coast: 900,000+ lose
    power, 400+ flights cancelled, Macy's parade postponed for the
    first time in its 100-year history. (Reuters, WSJ, The Times)
 2. Zelenskyy warns Russia is completing preparations for "a new
    massive strike" on Ukraine's power grid. (AP, Fox News)
 3. EU leaders cut budget talks short; 24 states back a EUR 45bn
    Ukraine loan, but no deal until December. (European Council,
    Reuters)
 4. DR Congo Ebola passes 12,000 confirmed cases, 5,904 dead — the
    second-largest outbreak on record. (Reuters, UN News)
 5. Kim Jong Un orders wider deployment of tactical nuclear weapons;
    nuclear status "absolutely inviolable". (Reuters, CNN)
 6. New Zealand final count: ruling coalition falls one seat short
    of a majority; Opportunity Party holds the balance. (Reuters,
    Electoral Commission NZ)
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
M = 28  # outer margin

PAPER = (248, 244, 232)
INK = (22, 22, 22)
MUTED = (98, 93, 82)
NAVY = (20, 38, 66)
CRIMSON = (172, 30, 20)
GOLD = (150, 110, 24)
FOREST = (26, 110, 52)
RUST = (198, 84, 16)
STEEL = (32, 76, 128)
CARD = (255, 253, 246)
CARD_EDGE = (205, 198, 178)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, font, fill, leading):
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def kicker(d, x, y, color, text):
    """Small coloured bar + caps kicker label."""
    d.rectangle([x, y + 2, x + 10, y + 14], fill=color)
    d.text((x + 18, y), text, font=fnt(SANS_B, 13), fill=color)
    return y + 20


def masthead(d):
    title = "FRIDAY ECHO"
    tf = fnt(SERIF_B, 74)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, M - 6), title, font=tf, fill=INK)
    y = M + 78
    d.line([(M, y), (W - M, y)], fill=INK, width=3)
    y += 10
    left = "FRIDAY, 27 NOVEMBER 2026"
    right = "SIX STORIES, EACH VERIFIED TWICE"
    sf = fnt(SANS_B, 14)
    d.text((M, y), left, font=sf, fill=MUTED)
    rw = d.textlength(right, font=sf)
    d.text((W - M - rw, y), right, font=sf, fill=MUTED)
    y += 26
    d.line([(M, y), (W - M, y)], fill=INK, width=6)
    return y + 14


def lead_block(d, y):
    # Full-width lead story: the Thanksgiving nor'easter.
    kicker(d, M, y, CRIMSON, "UNITED STATES  —  WEATHER")
    y += 26
    head = "Thanksgiving storm leaves 900,000 in the dark"
    hf = fnt(SANS_B, 36)
    lines = wrap(d, head, hf, W - 2 * M)
    y = draw_lines(d, lines, M, y, hf, INK, 42)
    y += 6
    body = ("A nor'easter battered the US East Coast on Thanksgiving, "
            "knocking out power to more than 900,000 homes and businesses, "
            "cancelling 400+ flights and postponing the Macy's parade for "
            "the first time in its 100-year history.")
    bf = fnt(SANS, 17)
    lines = wrap(d, body, bf, W - 2 * M)
    y = draw_lines(d, lines, M, y, bf, INK, 23)
    y += 6
    d.text((M, y), "Sources: Reuters · The Wall Street Journal · The Times",
           font=fnt(SANS, 12), fill=MUTED)
    return y + 30


def story_card(d, x, y, w, h, color, kick, head, body, source):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_EDGE, width=1)
    d.rectangle([x, y, x + w, y + 5], fill=color)
    ix, iy = x + 16, y + 18
    kicker(d, ix, iy, color, kick)
    iy += 26
    hf = fnt(SANS_B, 21)
    lines = wrap(d, head, hf, w - 32)
    iy = draw_lines(d, lines, ix, iy, hf, INK, 25)
    iy += 5
    bf = fnt(SANS, 15)
    lines = wrap(d, body, bf, w - 32)
    iy = draw_lines(d, lines, ix, iy, bf, INK, 20)
    d.text((ix, y + h - 26), source, font=fnt(SANS, 11), fill=MUTED)
    return y + h


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    y = masthead(d)
    y = lead_block(d, y)
    d.line([(M, y), (W - M, y)], fill=CARD_EDGE, width=2)
    y += 16

    gap = 16
    cw = (W - 2 * M - gap) // 2
    ch = 200
    x0, x1 = M, M + cw + gap
    story_card(d, x0, y, cw, ch, NAVY, "UKRAINE  —  WAR",
               "Zelenskyy warns of imminent strike on power grid",
               "Russia is completing preparations for \u201ca new massive "
               "strike\u201d on energy sites, Kyiv says, as crews repair "
               "the grid after overnight missiles and 113 drones.",
               "Sources: Associated Press · Fox News")
    story_card(d, x1, y, cw, ch, GOLD, "EUROPE  —  MONEY",
               "EU split as 24 states back \u20ac45bn Ukraine loan",
               "Leaders cut budget talks short and pushed a deal to "
               "December; the \u20ac45bn loan \u2014 \u20ac25bn for arms, "
               "\u20ac20bn for budgets \u2014 still awaits approval.",
               "Sources: European Council · Reuters")
    y += ch + gap
    story_card(d, x0, y, cw, ch, FOREST, "AFRICA  —  HEALTH",
               "Ebola in DR Congo passes 12,000 cases",
               "Confirmed cases reach 12,021 with 5,904 dead, the "
               "second-largest outbreak on record; fighting in Ituri "
               "forces health workers to evacuate.",
               "Sources: Reuters · UN News")
    story_card(d, x1, y, cw, ch, RUST, "ASIA  —  NUCLEAR",
               "Kim orders wider tactical nuclear deployment",
               "Pyongyang says its nuclear status is \u201cabsolutely "
               "inviolable\u201d and warns that denying it would be "
               "\u201ca declaration of war\u201d, KCNA reports.",
               "Sources: Reuters · CNN")
    y += ch + gap

    d.line([(M, y), (W - M, y)], fill=CARD_EDGE, width=2)
    y += 14
    kicker(d, M, y, STEEL, "OCEANIA  —  ELECTION")
    y += 26
    head = "Hung parliament: coalition falls one seat short"
    hf = fnt(SANS_B, 26)
    y = draw_lines(d, [head], M, y, hf, INK, 30)
    y += 4
    body = ("The final count leaves Luxon's coalition on 65 of 130 seats "
            "\u2014 one short of a majority \u2014 so the new Opportunity "
            "Party, with seven seats, holds the balance of power.")
    bf = fnt(SANS, 16)
    lines = wrap(d, body, bf, W - 2 * M)
    y = draw_lines(d, lines, M, y, bf, INK, 21)
    y += 5
    d.text((M, y), "Sources: Reuters · Electoral Commission NZ",
           font=fnt(SANS, 12), fill=MUTED)
    fy = H - M - 22
    d.line([(M, fy), (W - M, fy)], fill=INK, width=3)
    foot = "Drawn from scratch with Pillow \u2014 no photos. All six stories checked against at least two sources."
    ff = fnt(SANS, 12)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, fy + 10), foot, font=ff, fill=MUTED)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
