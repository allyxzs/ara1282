import argparse, json, sys
from .core import DEMO_DATE, analyze, chart_svg, demo_data
from .server import serve

TITLES = {"en": "Meeting Dashboard", "pt": "Painel de Reuniões", "es": "Panel de Reuniones"}
LABELS = {
 "en": ("meetings", "h", "cost", "goal", "above goal", "trend", "avg/meeting", "ranking"),
 "pt": ("reuniões", "h", "custo", "meta", "acima da meta", "tendência", "média/reunião", "ranking"),
 "es": ("reuniones", "h", "costo", "meta", "sobre la meta", "tendencia", "promedio/reunión", "ranking"),
}

def show(summary, lang="en", demo=False):
    meet, h, cost, goal, above, trend, avg, ranking = LABELS.get(lang, LABELS["en"])
    suffix = f" (demo, {DEMO_DATE})" if demo else ""
    print(f"ARA 1282 — {TITLES.get(lang, TITLES['en'])}{suffix}")
    for r in summary["records"]:
        flag = f"  ⚠ {above}" if r["above_goal"] else ""
        pct = f"{r['goal_pct']:.1f}%" if r["goal_pct"] is not None else "-"
        print(f"- {r['team']:<12} {r['week']}  {r['meetings']:>3} {meet}  "
              f"{r['hours']:>6.1f} {h}  {pct:>7} {goal}  {cost} {r['cost']:>9.2f}{flag}")
    t = summary["totals"]
    trend_txt = f"{t['trend_pct']:+.1f}%" if t["trend_pct"] is not None else "-"
    pct = f"{t['goal_pct']:.1f}%" if t["goal_pct"] is not None else "-"
    print(f"{t['hours']:.1f} {h} · {t['meetings']} {meet} · {cost} {t['cost']:.2f} · "
          f"{pct} {goal} · {avg} {t['avg_hours_per_meeting']:.2f} {h} · {trend} {trend_txt}")
    print(f"{ranking}: " + ", ".join(f"{r['team']} {r['hours']:.1f}{h}" for r in summary["ranking"]))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1282 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1282")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "panel", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_data()), a.lang, demo=True); return 0
    if a.cmd == "panel":
        if not a.arg:
            print("usage: ara1282 panel exemplo/reunioes.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
