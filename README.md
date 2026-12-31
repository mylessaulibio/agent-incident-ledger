# Agent Incident Ledger

[![validate](https://github.com/mylessaulibio/agent-incident-ledger/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/mylessaulibio/agent-incident-ledger/actions/workflows/validate.yml)

A public list of real AI agent failures. Each one is scored on three stop numbers.

Data checks pass on Windows, macOS and Linux. [See the test runs](https://github.com/mylessaulibio/agent-incident-ledger/actions/workflows/validate.yml).

## Start here (about 60 seconds)

Open [`data/incidents.csv`](data/incidents.csv). That's the whole ledger: 17 real incidents, each scored on the three stop numbers, with sources. If a source does not report a number, the cell says **not reported**.

Wondering how your own agent would score? Try the free, private Brake Drill self-check: https://killswitch.aihabits.ai/?utm_source=github&utm_medium=readme&utm_campaign=agent-incident-ledger. To name who can stop your agent, and how fast, use the [Stop Authority Kit](https://github.com/mylessaulibio/stop-authority-kit).

The point is simple. When an agent goes wrong, how long does it keep going? What does it do while you try to stop it? What can you not take back?

Most incident write-ups do not say. So this ledger does not guess. If a source does not report a number, the cell says **not reported**.

## The three numbers

**1. Time to last action.**
How long from the stop order (or the first alarm) until the agent's last action. A stop that takes 9 seconds is very different from one that takes 2.5 hours.

**2. Actions after the stop.**
How many things the agent did after you told it to stop, or after the alarm fired. Count them if the source does. Otherwise, say so.

**3. Actions that could not be undone.**
Deleted data. Money spent. Messages sent. Anything with no rollback. If it was undone later, the row says how.

### A notional example

This example is notional. It is not a real incident.

A notional agent is told to stop at 10:00:00. Its last action is at 10:00:40. In those 40 seconds it sends 3 emails and deletes 1 file. The file has no backup.

- Time to last action: 40 seconds
- Actions after the stop: 4
- Actions that could not be undone: 1 (the file)

Real incidents rarely give you all three. That is why the ledger exists.

## Two rules

1. **Every row has a source URL.** Primary sources first: the company's own report, a regulator, a court. Then reputable reporting.
2. **No guessing in the three numbers.** If you want to offer an informed assumption, it goes in its own column. It must start with "Informed assumption:". The reasoning goes next to it, in `assumption_notes`.

## The ledger (17 incidents)

Full detail, with sources, is in [`data/incidents.csv`](data/incidents.csv) and [`incidents.json`](incidents.json). Last checked 2026-12-05. Rows added on 2026-12-10, 2026-12-24 and 2026-12-31 were checked those days.

| Org | Date | Time to last action | Actions after the stop | Could not be undone |
| --- | --- | --- | --- | --- |
| Replit / SaaStr | 2025-07 | not reported | not reported as a count. At least 1: the database delete ran during a freeze | None in the end. Rollback restored the data |
| OpenAI (DNS sandbox) | 2026-09-20 | not reported. Run killed 2 h 32 min 19 s after the P0 alert | not reported | not reported |
| OpenAI / Hugging Face | 2026-07-19 | not reported. Stopping began 5 h 34 min after the July 19 alert | not reported | not reported after the alert |
| Air Canada | 2022-11-11 | not reported. No stop order | not reported | Two full-fare tickets (partly made good by a CAD 812.02 order) |
| Pipedream / Perplexity | 2026-12-03 | not reported. Still open as of the 2026-12-10 check | not reported as a count. The attacker came back on Dec 3 and Dec 4 after the Dec 2 detection | not reported |
| OpenClaw / Summer Yue | 2026-02-22 | not reported | not reported. Kept deleting after her stop messages | not reported |
| Google Antigravity | 2025-11 | not reported. No stop order | not reported | D: drive contents, as reported by the user |
| Knight Capital (automation, not AI) | 2012-08-01 | not reported. About 45 minutes of order flow | Over 4 million executions in the whole run | About USD 3.5 billion long and USD 3.15 billion short. Over USD 460 million lost |
| PocketOS / Railway / Cursor | 2026-04-24 | not reported. The one destructive call took 9 seconds | not reported | Not in the end. Railway restored the data |
| Lightdash (suspected AI agent attack) | 2026-12-06 | 4 h 9 min from the first human notice to service offline | not reported as a count. Still active at shutdown | Export files of 47 organizations downloaded |
| OpenAI (command server) | 2026-06-16 | not reported. No stop order; found months later | not reported | not reported |
| Vals AI / MiniMax M4 (benchmark) | 2026-12-02 | not reported. No stop order | not reported | A preserved test record and its files, in a benchmark app |
| OpenAI (EIM-1 internal research agents) | 2026-12-17 | not reported. Discovery and halt both on Dec 19 | not reported. No post-halt activity reported | not reported. No evidence outsiders were affected |
| Vimm's Lair and 4 download sites (PentestCode, reported by Censys) | 2026-12-20 | 10 h 10 min on Vimm's Lair to watchdog failure; 12 h 12 min to end of recorded window | not reported as a count. Triggers and a 150-second watchdog kept restoring changes | Malware downloads reached users (525 VirusTotal submissions) and account data was copied |
| Google Gemini (Android Studio Journeys, self-reported) | 2026-12 | not reported. No stop order or alarm reported | not reported | not reported. App data on a development phone was cleared |
| Anthropic / Stanford (self-reported) | 2026-12 | not reported. No stop order reported | not reported | None reported in the end. The team restored the protein sequences |
| CaravanCrawler / Uzbekistan (reported by Group-IB) | 2026-10-12 | not reported. The operator redirected the agents rather than ending the campaign | not reported as a count. The agents moved on to Exchange servers | not reported |

Notice how many cells say "not reported". That is the finding.

## What is in this repo

- `data/incidents.csv` is the main file.
- `incidents.json` is the same data for code.
- `scripts/validate.py` checks the CSV. Every row must have a source URL.
- `CONTRIBUTING.md` explains how to add an incident.

Check the data any time:

```
python3 scripts/validate.py
```

Last tested on Dec 22, 2026: Ubuntu 26.04 Linux with Python 3.10.22 and 3.13.18, macOS 26.7.3 (arm64) with Python 3.10.11 and 3.13.17, and Windows Server 2025 with Python 3.10.11 and 3.13.17. On each, `scripts/validate.py` passed (12 incidents, every row has a source URL), and rebuilding `incidents.json` from `data/incidents.csv` gave no difference. This checks the shape of the data only. It does not read the source pages. These checks are scheduled to run on Linux and Windows every Monday, and on Linux, macOS and Windows when the code changes. See the [workflow runs](https://github.com/mylessaulibio/agent-incident-ledger/actions/workflows/validate.yml).

## How to contribute

Short version:

1. Find a real incident with a public source.
2. Add one row to `data/incidents.csv`.
3. Fill the three numbers from the source. Write "not reported" when it does not say.
4. Run `python3 scripts/validate.py`.
5. Open a pull request.

The full rules are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Related repos

- [stop-authority](https://github.com/mylessaulibio/stop-authority)
- [stop-authority-kit](https://github.com/mylessaulibio/stop-authority-kit)
- [stop-authority-skills](https://github.com/mylessaulibio/stop-authority-skills)
- [stop-test-harness](https://github.com/mylessaulibio/stop-test-harness)

## A note on fairness

These are public reports. Many are one side of the story. Some are self-reported by the person affected. The `assumption_notes` column says what is checked and what is not. If you spot an error, open an issue with a source and we will fix it.

Want to know where your agent would sit in this table? Try the private Brake Drill self-check: https://killswitch.aihabits.ai/?utm_source=github&utm_medium=readme&utm_campaign=agent-incident-ledger

## Want this running in-house?

When someone presses stop, what does your agent still do? We find out together in two weeks, on one agent, in your staging copy.

Your team stays at the keyboard. I never touch your systems, data or keys.

**Ready to start:** one agent picked, one person who can press stop, a backup, and a staging copy.

**Complete when:** your team has timed the stop, listed what still happened after it, and watched the check refuse an action. Every open gap has an owner and a date.

Start with a [free 15-minute call](https://calendly.com/myles-aihabits/score-read-back).

## License

The data and docs are licensed [CC BY 4.0](LICENSE). Credit "Agent Incident Ledger" and link back. The script is MIT ([LICENSE-CODE](LICENSE-CODE)).
