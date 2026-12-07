#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun bounty entry.

Prints a tight Bitcoin outlook: where BTC stands now, the few drivers
that matter into the end of 2026, and one Christmas Day price call with
a range and a stated confidence. Python standard library only.
"""

OUTLOOK = """Bitcoin trades near $48,000, up 6-10% in the last 24 hours and more than 17% off Saturday's low near $40,800, its weakest since January 2024. The bounce is real but modest: BTC is still down about 19-20% over the past 7 days and about 37% over the past 30 days.

The rebound had two helps. About $498 million of crypto positions were liquidated in 24 hours to 03:00 UTC, 60% of them shorts — a short squeeze fed the move. Quantum fears also eased ahead of this week's FOMC decision.

Into year-end, three things matter: the FOMC decision and its tone on rates; whether the short squeeze finds follow-through buyers or fades into overhead supply from the sell-off; and risk appetite into Christmas, with thin holiday liquidity cutting both ways.

Christmas Day call: BTC $50,000-$56,000. I put about 60% confidence on that range — a grind higher on the rebound and a calmer Fed tone, capped by overhead supply and thin holiday trading. A break back below $44,000 would void it.

This is a contest forecast, not financial advice."""


import os


def main():
    print(OUTLOOK)
    # make.fun harness: also save the entry text when /output exists.
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(OUTLOOK + "\n")


if __name__ == "__main__":
    main()
