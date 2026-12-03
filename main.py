"""Seven-Day Desk-Break Plan — make.fun entry.

Bounty: u-kiencx-seven-day-desk-break-plan-ca8b5309.
One 5-minute, no-equipment desk-break routine per day for office workers:
stretches, eye rest, posture work and a breathing reset. Every day names
its exact moves, hold times / reps, and a workday time slot, so a beginner
can follow it cold. Writes the plan as one text to /output/entry.txt
(gate: 1-1000 UTF-8 characters, not only whitespace).
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

HEADER = "SEVEN-DAY DESK-BREAK PLAN: one 5-min routine a day, no equipment."
SAFETY = "Stop any move that hurts; never force a stretch."

# Each day: (weekday, workday time slot, focus, moves with seconds / reps).
# Moves are gentle, seated or standing at the desk, no equipment, no risky
# positions — safe for an ordinary office worker with no supervision.
DAYS = [
    ("MON", "10:00", "Eyes & neck",
     "20-20-20 — look 20 ft away 20 sec x3; slow neck rolls 5 each way; "
     "chin tucks hold 5 sec x8."),
    ("TUE", "11:30", "Shoulders",
     "rolls 10 back, 10 forward; cross-body stretch hold 20 sec each side; "
     "scapular squeeze hold 5 sec x10."),
    ("WED", "10:30", "Posture",
     "seated spinal twist hold 20 sec each side; chest opener hold 20 sec x2; "
     "sit tall, breathe 4-4-4 x4."),
    ("THU", "14:00", "Back",
     "seated cat-cow 8 slow rounds; knee-to-chest hold 20 sec each leg; "
     "standing side bend hold 15 sec each side."),
    ("FRI", "11:00", "Breathing",
     "box breathing 4-4-4-4 x5; shoulder shrugs hold 3 sec x10; "
     "wrist circles 10 each way."),
    ("SAT", "10:00", "Full reset",
     "neck stretch hold 20 sec each side; standing hamstring stretch hold "
     "20 sec each leg; slow belly breathing x6."),
    ("SUN", "15:00", "Eyes & posture",
     "palm eyes 30 sec; 20-20-20 x3; chin tucks x8; wall angels 8 slow reps. "
     "Repeat weekly; stop if pain."),
]


def build_plan() -> str:
    """Assemble the header, one line per day, into the entry text."""
    lines = [f"{HEADER} {SAFETY}"]
    for day, slot, focus, moves in DAYS:
        lines.append(f"{day} {slot} {focus}: {moves}")
    return "\n".join(lines)


def main() -> None:
    text = build_plan()
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"plan is {len(text)} chars, outside the 1-1000 gate")
    if not text.strip():
        raise SystemExit("plan must not be only whitespace")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
