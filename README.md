![DoneForge](assets/banner.svg)

# DoneForge — Finish It. Prove It. 🇮🇳

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Skill](https://img.shields.io/badge/Agent-Skill-blue.svg)](SKILL.md)
[![Made in India](https://img.shields.io/badge/Made%20in-India-orange.svg)](#)

**The skill that forces any coding agent to finish your actual task — 100%, with proof.**

Your agent stops at 40–70%? Adds useless code you never asked for? Gets stuck,
guesses, and quietly gives up? DoneForge
fixes all three with 7 gates every task must pass.

## The problem

| Agent habit | What you get |
|---|---|
| Stops early | "Mostly done" — the hard 30% missing |
| Scope creep | Auth, admin panel, dark mode… core still broken |
| Stuck = surrender | Same failed fix retried, then "not working" |
| Fake done | "Should work now" — never actually tested |

## The 7 gates

1. **Task Contract** — goal, numbered must-haves (R1, R2…), must-nots, and
   what "done" proof looks like. Written *before* any code.
2. **Scope Guard** — Exactly what was asked, nothing else. Every change maps to an R-number.
   Bonus features only if they pass 5 rules, listed separately, easy to remove.
3. **Overthinker Loop** — 3 approaches, failure modes, hidden requirements,
   kill criteria. Think hard on paper, build once.
4. **Verified Slices + Honest %** — completion % = *verified* must-haves /
   total. Effort and lines of code don't count.
5. **Stuck Protocol** — reproduce → read the full error → isolate → 3 ranked
   hypotheses → one variable at a time → search → **switch approach, never
   repeat a dead fix** → build the fallback → escalate only with evidence.
6. **Verification Gate** — walk the exact path the user walks. Evidence table
   or it isn't done. "Should work" is a banned phrase.
7. **Overthink Questions** — after delivering, the agent asks you 3–5 sharp
   questions a senior teammate would ask, so the next version is stronger.

## Install

Works with any agent that reads skills or instruction files — Claude Code,
OpenCode, Codex, Cursor, and friends.

```bash
git clone https://github.com/XKaiiddo/DoneForge.git
cd DoneForge
bash scripts/install.sh
```

Or manually: copy `SKILL.md` (plus `references/` and `templates/`) into your
agent's skills folder — or paste `SKILL.md` into your `AGENTS.md`, rules file,
or system prompt. It is plain Markdown; no dependencies.

## What to tell your AI

> Use the DoneForge skill for this task. First show me the task contract
> (must-haves R1, R2…, must-nots, done-proof). Build in verified slices,
> report honest completion %, add nothing outside scope, and if you get
> stuck run the Stuck Protocol instead of stopping. End with evidence and
> overthink questions.

## Checker

Score any contract/report before accepting "done":

```bash
python3 scripts/doneforge_check.py templates/final-report.md
python3 tests/test_doneforge_check.py   # 3/3 tests
```

It catches claimed-100%-but-checkboxes-say-33%, DONE with unchecked
must-haves, banned phrases, and missing evidence.

## What's inside

```
SKILL.md                  the 7 gates (the skill itself)
references/               overthink loop · stuck recovery · scope guard
                          verification · question bank · anti-patterns
templates/                task contract · progress ledger · final report
examples/                 half-done bugfix · scope creep · stuck & confused
scripts/                  doneforge_check.py · install.sh
tests/                    checker tests
```

## Honest limits

A skill shapes behaviour; it cannot give a weak model new abilities, and no
prompt can guarantee 100% on every task. What DoneForge guarantees is the
*process*: contract first, scope locked, stuck handled by protocol, done
only with evidence, and an honest percentage when it falls short.

## License

MIT — use it, fork it, ship it. Made in India by [XKaiiddo](https://github.com/XKaiiddo).
