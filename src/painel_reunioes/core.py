"""Core calculations for ARA 1282 Meeting Dashboard.

Input shape (JSON):
{
  "goal_hours_per_week": 40,          // person-hours goal per team, per week
  "records": [
    {"team": "Platform", "week": "2026-W50", "meetings": 14,
     "total_hours": 52.0,             // person-hours, OR use the pair below
     "people": 9, "hourly_cost": 85},
    {"team": "Design", "week": "2026-W50", "meetings": 9,
     "duration_hours": 0.75,          // average duration per meeting
     "participants": 5,               // average participants per meeting
     "people": 6, "hourly_cost": 70}
  ]
}
When total_hours is absent, person-hours = meetings * duration_hours * participants.
"""
from collections import defaultdict

DEMO_DATE = "2026-12-17"


def _num(value, field, minimum=0.0):
    try:
        v = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{field} must be a number")
    if v < minimum:
        raise ValueError(f"{field} must be >= {minimum}")
    return v


def normalize_record(rec, index=0):
    if not isinstance(rec, dict):
        raise ValueError(f"record {index} must be an object")
    team = str(rec.get("team", "")).strip()
    week = str(rec.get("week", "")).strip()
    if not team:
        raise ValueError(f"record {index}: team is required")
    if not week:
        raise ValueError(f"record {index}: week is required")
    meetings = int(_num(rec.get("meetings", 0), "meetings"))
    if "total_hours" in rec and rec["total_hours"] is not None:
        hours = _num(rec["total_hours"], "total_hours")
    elif "duration_hours" in rec and "participants" in rec:
        duration = _num(rec["duration_hours"], "duration_hours")
        participants = _num(rec["participants"], "participants")
        hours = meetings * duration * participants
    else:
        raise ValueError(
            f"record {index}: provide total_hours or duration_hours+participants")
    people = rec.get("people")
    people = int(_num(people, "people", 1)) if people else None
    hourly_cost = _num(rec.get("hourly_cost", 0), "hourly_cost")
    return {
        "team": team, "week": week, "meetings": meetings,
        "hours": round(hours, 2), "people": people,
        "hourly_cost": hourly_cost,
        "cost": round(hours * hourly_cost, 2),
        "hours_per_person": round(hours / people, 2) if people else None,
        "avg_hours_per_meeting": round(hours / meetings, 2) if meetings else 0.0,
    }


def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object with goal_hours_per_week and records")
    goal = _num(data.get("goal_hours_per_week", 0), "goal_hours_per_week")
    raw = data.get("records")
    if not isinstance(raw, list) or not raw:
        raise ValueError("records must be a non-empty list")
    records = [normalize_record(r, i) for i, r in enumerate(raw)]
    for r in records:
        r["goal_hours"] = goal
        r["goal_pct"] = round(100.0 * r["hours"] / goal, 1) if goal else None
        r["above_goal"] = bool(goal and r["hours"] > goal)

    total_hours = round(sum(r["hours"] for r in records), 2)
    total_meetings = sum(r["meetings"] for r in records)
    total_cost = round(sum(r["cost"] for r in records), 2)
    goal_total = goal * len(records)

    by_team = defaultdict(list)
    by_week = defaultdict(list)
    for r in records:
        by_team[r["team"]].append(r)
        by_week[r["week"]].append(r)

    ranking = []
    for team, rows in by_team.items():
        hours = round(sum(r["hours"] for r in rows), 2)
        meetings = sum(r["meetings"] for r in rows)
        people = max((r["people"] or 0) for r in rows) or None
        team_goal = goal * len(rows)
        ranking.append({
            "team": team, "weeks": len(rows), "meetings": meetings,
            "hours": hours, "people": people,
            "hours_per_person": round(hours / people, 2) if people else None,
            "cost": round(sum(r["cost"] for r in rows), 2),
            "goal_hours": team_goal,
            "goal_pct": round(100.0 * hours / team_goal, 1) if team_goal else None,
            "above_goal": bool(team_goal and hours > team_goal),
            "avg_hours_per_meeting": round(hours / meetings, 2) if meetings else 0.0,
        })
    ranking.sort(key=lambda t: (-t["hours"], t["team"]))

    weeks = []
    for week in sorted(by_week):
        rows = by_week[week]
        hours = round(sum(r["hours"] for r in rows), 2)
        weeks.append({"week": week, "hours": hours,
                      "meetings": sum(r["meetings"] for r in rows),
                      "cost": round(sum(r["cost"] for r in rows), 2)})
    trend_pct = None
    if len(weeks) >= 2 and weeks[0]["hours"]:
        trend_pct = round(100.0 * (weeks[-1]["hours"] - weeks[0]["hours"])
                          / weeks[0]["hours"], 1)

    return {
        "goal_hours_per_week": goal,
        "records": sorted(records, key=lambda r: (r["week"], -r["hours"], r["team"])),
        "ranking": ranking,
        "weeks": weeks,
        "above_goal": [f"{r['team']} ({r['week']})" for r in records if r["above_goal"]],
        "totals": {
            "hours": total_hours,
            "meetings": total_meetings,
            "cost": total_cost,
            "teams": len(by_team),
            "weeks": len(by_week),
            "goal_hours": goal_total,
            "goal_pct": round(100.0 * total_hours / goal_total, 1) if goal_total else None,
            "avg_hours_per_meeting": round(total_hours / total_meetings, 2)
                                     if total_meetings else 0.0,
            "trend_pct": trend_pct,
        },
    }


def demo_data():
    """Deterministic fictional demo (fixed reference date 2026-12-17)."""
    return {
        "goal_hours_per_week": 40,
        "records": [
            {"team": "Platform", "week": "2026-W50", "meetings": 16,
             "total_hours": 58.0, "people": 9, "hourly_cost": 85},
            {"team": "Product", "week": "2026-W50", "meetings": 12,
             "duration_hours": 1.0, "participants": 4, "people": 7, "hourly_cost": 80},
            {"team": "Design", "week": "2026-W50", "meetings": 9,
             "duration_hours": 0.75, "participants": 5, "people": 6, "hourly_cost": 70},
            {"team": "Support", "week": "2026-W50", "meetings": 10,
             "total_hours": 30.0, "people": 8, "hourly_cost": 55},
            {"team": "Platform", "week": "2026-W51", "meetings": 13,
             "total_hours": 44.0, "people": 9, "hourly_cost": 85},
            {"team": "Product", "week": "2026-W51", "meetings": 11,
             "duration_hours": 0.75, "participants": 5, "people": 7, "hourly_cost": 80},
            {"team": "Design", "week": "2026-W51", "meetings": 8,
             "duration_hours": 0.5, "participants": 6, "people": 6, "hourly_cost": 70},
            {"team": "Support", "week": "2026-W51", "meetings": 9,
             "total_hours": 27.0, "people": 8, "hourly_cost": 55},
        ],
    }


def chart_svg(data=None):
    """Deterministic SVG: person-hours per team/week vs the weekly goal."""
    summary = analyze(data or demo_data())
    rows = summary["records"]
    goal = summary["goal_hours_per_week"]
    width, row_h, pad = 880, 44, 28
    height = 120 + row_h * len(rows) + 30
    label_w, bar_max = 210, width - 210 - 120
    peak = max([r["hours"] for r in rows] + [goal, 1.0])
    scale = bar_max / peak
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" font-family="Segoe UI, Arial, sans-serif">',
        f'<rect width="{width}" height="{height}" fill="#04121c"/>',
        f'<rect x="12" y="12" width="{width-24}" height="{height-24}" rx="18" '
        f'fill="#07202f" stroke="#0e3a4d"/>',
        f'<text x="{pad}" y="52" font-size="26" font-weight="700" fill="#e8fbff">'
        f'ARA 1282 — Meeting hours vs goal</text>',
        f'<text x="{pad}" y="78" font-size="14" fill="#7fd8ea">'
        f'Person-hours per team/week · goal {goal:g} h · demo {DEMO_DATE}</text>',
    ]
    goal_x = label_w + goal * scale
    for i, r in enumerate(rows):
        y = 104 + i * row_h
        w = max(2.0, r["hours"] * scale)
        color = "#ff5470" if r["above_goal"] else "#00e5ff"
        parts.append(
            f'<text x="{pad}" y="{y+20}" font-size="14" fill="#c9f4fb">'
            f'{r["team"]} · {r["week"]}</text>')
        parts.append(
            f'<rect x="{label_w}" y="{y}" width="{w:.1f}" height="24" rx="7" '
            f'fill="{color}" opacity="0.88"/>')
        parts.append(
            f'<text x="{label_w + w + 10:.1f}" y="{y+18}" font-size="14" '
            f'font-weight="700" fill="#e8fbff">{r["hours"]:g} h'
            f'{" · " + str(r["goal_pct"]) + "%" if r["goal_pct"] is not None else ""}</text>')
    parts.append(
        f'<line x1="{goal_x:.1f}" y1="96" x2="{goal_x:.1f}" '
        f'y2="{104 + row_h * len(rows) - 8}" stroke="#ffe45e" stroke-width="2" '
        f'stroke-dasharray="6 5"/>')
    parts.append(
        f'<text x="{goal_x + 6:.1f}" y="{height - 34}" font-size="13" '
        f'fill="#ffe45e">goal {goal:g} h</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
