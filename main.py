#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: one short plan, one routine a day.

The program writes the plan to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

ENTRY = """Seven Days to Unfold

Stay comfortable. Stop for pain, tingling or dizziness. No equipment.

Day 1: Neck & shoulders (1 min)
Feet flat. Turn head left, center, right, 3 times each way. Roll shoulders back 5 times.

Day 2: Eye rest (1 min)
Look 20 feet away 20 seconds. Blink gently 5 times, then look far away 20 more seconds.

Day 3: Chest & posture (1 min)
Sit tall, arms loose. Draw shoulders back and down for a light chest stretch. Hold 20 seconds, breathe normally.

Day 4: Hands & wrists (1 min)
Forearms on thighs. Open hands wide, close loosely, 8 times. Shake hands gently 10 seconds.

Day 5: Legs (2 min)
Walk easy 2 minutes on a clear, level floor. Or seated: lift each knee a few inches, alternating, 2 minutes.

Day 6: Breathing (2 min)
Feet flat. Breathe in through nose, out through mouth, 2 minutes. Keep breaths comfortable; never hold it.

Day 7: All together (3 min)
Look far away 20 seconds, walk easy 1 minute (or Day 5 seated), then breathe gently 1 minute."""

OUT_PATH = "/output/entry.txt"
LOWER = 1
UPPER = 1000


def validate_plan(text):
    """Refuse a plan the gate would reject: outside 1-1000 chars, or blank."""
    n = len(text)
    ok = LOWER <= n <= UPPER and text.strip() != ""
    if not ok:
        raise SystemExit("desk plan is %d chars, must be 1-1000 and non-blank" % n)


def main():
    validate_plan(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
