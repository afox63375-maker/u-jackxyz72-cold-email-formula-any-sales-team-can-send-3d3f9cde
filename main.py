#!/usr/bin/env python3
"""The Any-Product Cold Email — a copy-paste formula any sales team can send.

Writes one UTF-8 text (<=1000 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Python standard library only.
"""

import os

ENTRY = """The Any-Product Cold Email
Swap every [bracket] in seconds; delete the labels before sending.
Keep the filled email under 75 words — one idea, one ask.

SUBJECT — pick one:
1. [Company] + [result] in [time]?
2. Quick idea for [team]'s [pain]
3. How [peer] cut [pain] by [metric]
4. Saw [trigger] — one thought for [Company]

Hi [Name],

OPENER: Saw [trigger: launch / hire / post] at [Company] — congrats.
Most [team] leads I talk to then hit [pain] as things grow.
"""

ENTRY += """
BODY: We help [similar team] get [result] without [tradeoff].
[Peer] saw [metric] in [timeframe] — happy to share exactly how.

CTA: Open to a 15-min look Thursday, or should I send the
2-min breakdown instead?

Thanks,
[Your name]
P.S. Wrong person? Point me to [team]'s lead and I'll take it from there.

FOLLOW-UP (day 3) — Subject: Re: [subject above]
Hi [Name], floating this up with one new angle: [one specific
idea for Company]. Worth a look? Reply "close" and I'll close the loop.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
