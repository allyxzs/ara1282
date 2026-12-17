![ARA 1282 demo](assets/demo.gif)

# ARA 1282 — Meeting Dashboard

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![logo](assets/logo.svg)

> **See where the week goes.** Meeting hours, cost and goals by team — on your machine only.

Part of the ARA family (12xx — Work, Business & Production). A local, private
dashboard that turns meeting records into numbers you can act on: person-hours
per team and week, estimated cost, percentage of the weekly goal, teams above
the goal, week-over-week trend, team ranking and average per meeting.

## What it does

- Input: a weekly goal (person-hours per team) plus records with `team`,
  `week`, `meetings` and either `total_hours` or
  `duration_hours` × `participants`. Optional `people` (hours per person)
  and `hourly_cost` (estimated cost).
- Computes total and per-person hours, estimated cost, % of goal per
  team/week and overall, team-weeks above the goal, trend between the first
  and last week, team ranking and average person-hours per meeting.
- Web UI in **English, Portuguese and Spanish** (selector, saved preference,
  English by default): a hero panel with the big meeting-hours number, KPI
  cards, neon-cyan bars per team/week against the goal line, and the ranking.
- Dark premium glass/neon dashboard, zero dependencies, Python standard
  library only, binds only to `127.0.0.1:12820`.

## Demo (deterministic, fictional data, 2026-12-17)

```console
$ ./bin/ara1282 demo
ARA 1282 — Meeting Dashboard (demo, 2026-12-17)
- Platform     2026-W50   16 meetings    58.0 h   145.0% goal  cost   4930.00  ⚠ above goal
- Product      2026-W50   12 meetings    48.0 h   120.0% goal  cost   3840.00  ⚠ above goal
- Design       2026-W50    9 meetings    33.8 h    84.4% goal  cost   2362.50
- Support      2026-W50   10 meetings    30.0 h    75.0% goal  cost   1650.00
- Platform     2026-W51   13 meetings    44.0 h   110.0% goal  cost   3740.00  ⚠ above goal
- Product      2026-W51   11 meetings    41.2 h   103.1% goal  cost   3300.00  ⚠ above goal
- Support      2026-W51    9 meetings    27.0 h    67.5% goal  cost   1485.00
- Design       2026-W51    8 meetings    24.0 h    60.0% goal  cost   1680.00
306.0 h · 88 meetings · cost 22987.50 · 95.6% goal · avg/meeting 3.48 h · trend -19.7%
ranking: Platform 102.0h, Product 89.2h, Design 57.8h, Support 57.0h
```

![print](assets/print.png)

![chart](assets/grafico.svg)

## How to run

```bash
./bin/ara1282 demo                      # fictional demo (--lang en|pt|es)
./bin/ara1282 panel exemplo/reunioes.json
./bin/ara1282 grafico assets/grafico.svg
./bin/ara1282 serve                     # http://127.0.0.1:12820
./bin/ara1282 --version
make test                               # unittest suite
make check                              # tests + chart diff + demo + example
```

Requires Python 3.10+. No packages to install.

## API

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1282", "porta": 12820}` |
| `GET /api/demo` | Analyzed fictional demo |
| `GET /api/demo-input` | Raw demo input JSON (used by the page) |
| `POST /api/panel` | Body: `{"goal_hours_per_week": 40, "records": [...]}` → full analysis |

## Tests

13 `unittest` tests: core math (totals, duration×participants, cost, goal %,
above-goal, ranking, trend, invalid input), deterministic chart matching
`assets/grafico.svg`, trilingual UI (three i18n dictionaries with identical
keys, selector, localStorage, English default), the three READMEs linking to
each other, and the example file.

## Privacy

Everything runs locally. The server binds only to `127.0.0.1:12820`, makes no
external requests, has no telemetry and stores nothing: your meeting data
never leaves the machine.

## Honest limits

- Hours are **person-hours**: a 1 h meeting with 6 people counts 6 h. If your
  source already reports elapsed hours, convert before feeding it in.
- Cost is a simple estimate (person-hours × average hourly cost you provide);
  it ignores taxes, overhead and context-switching.
- The goal is a single number per team/week; different goals per team are not
  supported yet.
- It analyzes the records you give it — it does not connect to any calendar.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
