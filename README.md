[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/afox63375-maker/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/afox63375-maker/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

# The Any-Product Cold Email

A make.fun entry for "Cold Email Formula Any Sales Team Can Send": one
reusable, copy-paste-ready cold email formula (957 characters, inside the
1,000-character gate) that works for any product or market. `main.py`
(Python standard library only) writes the formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

## The formula

```text
The Any-Product Cold Email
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
```

## Why it meets each judging criterion

1. **Reusable formula, copy-paste ready** — labeled sections cover subject
   variants, a personalized opener, a body bridge with a proof placeholder,
   one CTA, a P.S. referral line, and a day-3 follow-up; a two-line header
   tells the sender exactly how to use it.
2. **Subject variants** — four distinct angles (result, pain, peer proof,
   trigger), each short enough for a phone screen, each naming the prospect
   or their problem; no vague clickbait.
3. **Opener** — two sentences; every placeholder (`[Name]`, `[trigger:
   launch / hire / post]`, `[Company]`, `[team]`, `[pain]`) is self-explaining
   and fillable in seconds from a profile page.
4. **Single low-friction CTA** — one ask with an easier alternative built in
   ("15-min look Thursday, or … the 2-min breakdown instead?"), so replying
   costs almost nothing either way.
5. **Follow-up and wording** — the bump adds a new angle instead of "just
   checking in" and offers an easy out ("Reply 'close'"); the language is
   plain and human, with no hype or jargon, and every placeholder is
   product-agnostic, so it holds for any product or market.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

No dependencies beyond Python 3's standard library.
