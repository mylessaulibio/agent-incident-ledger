# Contributing

Thanks for adding an incident. Here is how to do it well.

## The sourcing rule

**No source URL, no row.**

- Every row needs at least one public URL.
- Prefer primary sources: the company's incident page, a regulator filing, a court or tribunal decision, a status page.
- Next best is reputable reporting. Use two outlets when the story is self-reported.
- Do not use social posts alone, unless the person affected is the source. If so, say "self-reported" in `assumption_notes`.
- Do not use AI-written summary sites as the only source.
- Open every link before you add it. Set `last_checked` to the date you did.

## The three numbers

Fill these from the source only.

| Column | What it holds |
| --- | --- |
| `time_to_last_action` | Time from the stop order (or first alarm) to the agent's last action |
| `actions_after_stop` | What the agent did after the stop or alarm. A count if the source gives one |
| `irreversible_actions` | What could not be undone. Say if it was later recovered |

If the source does not say, write **not reported**. You can add a reason after it, like `not reported; no stop order was given`.

Do not write a guess in these columns. If you cannot compute a number from the source's own timestamps, it is not reported.

## Informed assumptions

Sometimes a reasonable estimate helps. Use it only like this:

1. Put it in `informed_assumption`.
2. Start it with `Informed assumption:`.
3. Write the reasoning in `assumption_notes`. Show the sums.
4. Keep the three number columns as they were.

## Computed numbers

If you work out a time from two timestamps in the source, that is fine. Say how you did it. Example: "computed from OpenAI's published timestamps."

## Other columns

- `id`: short, lowercase, unique. Org, topic, year-month.
- `date`: `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. Use the date of the failure. If the sources do not give the day, use `YYYY-MM`.
- `stop_or_alarm_time`: the stop order or the first alarm. Include the time zone if the source gives one. If it does not, say so.
- `halt_time` and `time_to_halt`: when the run was actually stopped, and how long that took. These are separate from the agent's last action.
- `kind`: for example `AI agent`, `AI chatbot`, `Automation (not AI)`.
- `what_happened`: plain words, short sentences. No quotes longer than a few words. Never invent a quote.
- `sources`: URLs separated by `;`, no spaces.

## Style

- Plain, short sentences.
- No em dashes.
- Call example data "notional".
- Be fair. Report what the source says, not what you wish it said.
- Do not name private people. Use names the public sources already use.

## Before you open a pull request

```
python3 scripts/validate.py
```

It checks that each row has a source URL, the three numbers are filled, informed assumptions are labeled, and the CSV and JSON match.

If you edit the CSV, run `python3 scripts/csv_to_json.py` so the JSON matches. The validator tells you if they differ.

## Corrections

Found a mistake? Open an issue with the row id and a source. Fixes with sources are always welcome.

## License

By contributing, you agree your data is licensed under CC BY 4.0 and any code under MIT.
