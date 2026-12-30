"""Show how long an agent takes to reply, split by stage, as p50 and p95.

    python reply_speed.py turns.jsonl    your own log, one JSON object per line
    python reply_speed.py                invented figures, to see the layout

Every turn needs six readings in milliseconds, all taken from the same clock:
caller_stopped, turn_closed, text_ready, model_started, voice_started, sound_sent.
Set "lookup" to true when the agent had to fetch something during the turn.
"""
import json
import math
import random
import sys

STEPS = [
    ("End of turn", "caller_stopped", "turn_closed"),
    ("Transcript", "turn_closed", "text_ready"),
    ("Model starts", "text_ready", "model_started"),
    ("Voice starts", "model_started", "voice_started"),
    ("Sound sent", "voice_started", "sound_sent"),
    ("WHOLE GAP", "caller_stopped", "sound_sent"),
]


def nearest_rank(readings, percent):
    """Pick a percentile that is one of the readings, never a value in between."""
    in_order = sorted(readings)
    position = math.ceil(percent / 100 * len(in_order)) - 1
    return in_order[max(0, position)]


def invented_turns(how_many=400):
    dice = random.Random(7)
    for number in range(how_many):
        lookup = number % 5 == 0
        typical = (290, 70, 1100 if lookup else 330, 130, 45)
        elapsed = 0
        turn = {"lookup": lookup, "caller_stopped": 0}
        for (_, _, finish), centre in zip(STEPS, typical):
            elapsed += max(5, int(dice.gauss(centre, centre * 0.25)))
            turn[finish] = elapsed
        yield turn


def print_table(heading, turns):
    if not turns:
        return
    print(f"\n{heading}: {len(turns)} turns")
    if len(turns) < 200:
        print("  Fewer than 200 turns here, so p95 is only a rough guide.")
    print(f"  {'Stage':<20}{'p50 ms':>8}{'p95 ms':>8}")
    for label, start, finish in STEPS:
        waits = [turn[finish] - turn[start] for turn in turns]
        print(f"  {label:<20}{nearest_rank(waits, 50):>8}{nearest_rank(waits, 95):>8}")


def summarise(turns):
    print_table("No lookup", [t for t in turns if not t.get("lookup")])
    print_table("With a lookup", [t for t in turns if t.get("lookup")])


if __name__ == "__main__":
    assert nearest_rank(list(range(1, 101)), 95) == 95
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as log:
            summarise([json.loads(row) for row in log if row.strip()])
    else:
        print("These figures are invented. Pass a log file to see your own.")
        summarise(list(invented_turns()))
