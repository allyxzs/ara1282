"""Generate assets/print.png and assets/demo.gif with PIL (dark, neon cyan).

Mirrors the real UI: hero meeting-hours number, KPI cards and
team/week bars vs. the weekly goal. Deterministic fictional demo data.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from painel_reunioes.core import analyze, demo_data

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
W, H = 1200, 760
BG = (3, 16, 26)
CARD = (8, 36, 52)
LINE = (15, 66, 88)
CYAN = (0, 229, 255)
TEAL = (55, 244, 212)
ROSE = (255, 84, 112)
AMBER = (255, 228, 94)
TXT = (232, 251, 255)
MUT = (143, 211, 228)


def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def card(d, box, fill=CARD):
    d.rounded_rectangle(box, radius=20, fill=fill, outline=LINE, width=2)


def frame(summary, progress=1.0):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img, "RGBA")
    for i in range(26):  # soft cyan glow, top right
        d.ellipse([W - 420 + i * 6, -260 + i * 4, W + 160 - i * 6, 260 - i * 4],
                  fill=(0, 229, 255, 5))
    # header
    d.rounded_rectangle([36, 30, 96, 90], radius=16, fill=(0, 57, 77),
                        outline=CYAN, width=2)
    d.ellipse([52, 44, 80, 72], outline=TXT, width=4)
    d.line([66, 50, 66, 59, 73, 63], fill=CYAN, width=4)
    d.text((112, 34), "ARA 1282 — Meeting Dashboard", font=font(34, True), fill=TXT)
    d.text((114, 78), "Meeting numbers and goals by team and week · local & private",
           font=font(18), fill=MUT)
    for i, lang in enumerate(("EN", "PT", "ES")):
        x = W - 216 + i * 62
        on = lang == "EN"
        d.rounded_rectangle([x, 36, x + 52, 72], radius=18,
                            fill=CYAN if on else (10, 38, 54), outline=LINE, width=2)
        d.text((x + 13, 44), lang, font=font(17, True),
               fill=(2, 34, 46) if on else TXT)
    tot = summary["totals"]
    # hero card
    card(d, [36, 118, 700, 300], fill=(6, 52, 74))
    d.text((62, 140), "HOURS IN MEETINGS (PERSON-HOURS)", font=font(16, True), fill=MUT)
    shown = tot["hours"] * progress
    d.text((60, 166), f"{shown:,.1f}", font=font(92, True), fill=TXT)
    d.text((392, 228), "h", font=font(34, True), fill=TEAL)
    d.text((62, 266), f"{tot['meetings']} meetings · {tot['teams']} teams · "
                       f"{tot['weeks']} weeks", font=font(19), fill=MUT)
    # KPI cards
    kpis = [("OF THE WEEKLY GOAL", f"{tot['goal_pct']:.1f}%"),
            ("ESTIMATED COST", f"{tot['cost']:,.0f}"),
            ("AVG PER MEETING", f"{tot['avg_hours_per_meeting']:.2f} h"),
            ("WEEK TREND", f"{tot['trend_pct']:+.1f}%")]
    for i, (label, value) in enumerate(kpis):
        x = 724 + (i % 2) * 226
        y = 118 + (i // 2) * 96
        card(d, [x, y, x + 212, y + 84])
        d.text((x + 16, y + 13), label, font=font(13, True), fill=MUT)
        d.text((x + 16, y + 36), value, font=font(32, True), fill=CYAN)
    # bars
    card(d, [36, 322, W - 36, H - 30])
    d.text((62, 342), "HOURS PER TEAM / WEEK VS. GOAL (YELLOW LINE)",
           font=font(16, True), fill=MUT)
    rows = summary["records"]
    peak = max([r["hours"] for r in rows] + [summary["goal_hours_per_week"], 1])
    x0, x1 = 300, W - 252
    goal_x = x0 + (x1 - x0) * summary["goal_hours_per_week"] / peak
    for i, r in enumerate(rows):
        y = 384 + i * 40
        d.text((62, y + 2), f"{r['team']} · {r['week']}", font=font(18), fill=TXT)
        d.rounded_rectangle([x0, y, x1, y + 24], radius=8, fill=(255, 255, 255, 18))
        w = (x1 - x0) * r["hours"] / peak * progress
        if w > 4:
            d.rounded_rectangle([x0, y, x0 + w, y + 24], radius=8,
                                fill=ROSE if r["above_goal"] else CYAN)
        d.text((x1 + 16, y + 1), f"{r['hours']:.1f} h · {r['goal_pct']:.1f}%",
               font=font(18, True), fill=ROSE if r["above_goal"] else TXT)
    d.line([goal_x, 376, goal_x, 384 + len(rows) * 40 - 12], fill=AMBER, width=3)
    return img


def main():
    summary = analyze(demo_data())
    assets = os.path.join(ROOT, "assets")
    os.makedirs(assets, exist_ok=True)
    frame(summary, 1.0).save(os.path.join(assets, "print.png"))
    frames = [frame(summary, p) for p in
              (0.12, 0.3, 0.48, 0.66, 0.82, 0.94, 1.0, 1.0)]
    frames[0].save(os.path.join(assets, "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=420, loop=0)
    print("wrote assets/print.png and assets/demo.gif")


if __name__ == "__main__":
    main()
