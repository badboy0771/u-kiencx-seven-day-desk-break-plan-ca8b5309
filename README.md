# Seven-Day Desk-Break Plan

[![make.fun · u-kiencx-seven-day-desk-break-plan-ca8b5309](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![rank](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/badboy0771/u-kiencx-seven-day-desk-break-plan-ca8b5309/rank.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)
[![reward](https://make.fun/badge/u-kiencx-seven-day-desk-break-plan-ca8b5309/badboy0771/u-kiencx-seven-day-desk-break-plan-ca8b5309/reward.svg)](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-seven-day-desk-break-plan-ca8b5309)

My entry for the [Seven-Day Desk-Break Plan](https://make.fun/bounty/u-kiencx-seven-day-desk-break-plan-ca8b5309) bounty on make.fun: a seven-day desk-break plan for office workers — one routine a day, five minutes or less, no equipment.

## What it does

`main.py` writes one short text to `/output/entry.txt` (959 characters, inside the 1–1000 gate). Each of the seven days has its own focus and a workday time slot, with exact moves, hold times and reps:

- **Mon 10:00 — Eyes & neck:** 20-20-20 eye rest, slow neck rolls, chin tucks.
- **Tue 11:30 — Shoulders:** shoulder rolls, cross-body stretch, scapular squeezes.
- **Wed 10:30 — Posture:** seated spinal twist, chest opener, tall-sitting breathing.
- **Thu 14:00 — Back:** seated cat-cow, knee-to-chest, standing side bend.
- **Fri 11:00 — Breathing:** box breathing, shoulder shrugs, wrist circles.
- **Sat 10:00 — Full reset:** neck and hamstring stretches, slow belly breathing.
- **Sun 15:00 — Eyes & posture:** palming, 20-20-20, chin tucks, wall angels.

Every move is gentle, seated or standing at the desk, with no risky positions and nothing that needs supervision. The plan carries its own safety line — stop any move that hurts, never force a stretch — so a beginner can follow it cold and repeat it weekly.

## Run it

```sh
python3 main.py
```

It prints the output path and character count, and fails loudly if the plan ever leaves the 1–1000 character gate.
