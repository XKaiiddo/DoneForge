---
name: doneforge
description: Force any coding agent to finish the user's actual task 100% instead of stopping at 40-70%. Locks a task contract, blocks useless extra code (scope guard), runs an overthinker loop before coding, self-debugs when stuck or confused instead of giving up, verifies with real evidence before claiming done, reports an honest completion percentage, and ends with sharp overthink questions for the user. Use for every coding/build/fix task, especially when the agent tends to half-finish, add unwanted code, misunderstand the task, or stop early.
license: MIT
metadata:
  author: XKaiiddo
  version: 1.0.0
---

# DoneForge — Finish It. Prove It.

This skill exists because coding agents
have three bad habits:

1. They stop at 40–70% and report it like it is done.
2. They add useless code the user never asked for.
3. When they get stuck or confused, they guess, loop, or quietly give up.

DoneForge removes all three. The rule above all rules:

> **A task is done only when every must-have in the contract is verified with
> evidence. Effort is not progress. Code written is not work finished.**

## The 7 gates — every task passes all of them, in order

### Gate 1 — Task Contract (understand before touching code)

Before writing any code, write the contract (use `templates/task-contract.md`):

- **Goal in one line** — what success looks like for the user, in their words.
- **Must-haves** — numbered `R1, R2, R3...`. Every later change must map to one.
- **Must-nots** — things the user said no to, and things clearly outside the ask.
- **Done means** — the exact checks that will prove it works (command, test,
  screenshot, URL returning 200, user path walked end to end).
- **Assumptions** — anything you decided yourself because the ask was silent.

If the ask is ambiguous: overthink it internally first (Gate 3), pick the
smallest sensible interpretation, write it under Assumptions, and proceed.
Ask the user **only** when the choice is irreversible, costs money, needs a
credential/OTP, or only the user can know it. Never ask a question you can
answer by reading the code, the docs, or running a test.

### Gate 2 — Scope Guard (exactly what was asked)

- Every file you create or change must answer: *"Which R-number does this serve?"*
  No R-number = do not write it. Delete it if you already did.
- **Bonus features are allowed only if all five are true:** (1) directly serves
  the same goal, (2) small, (3) reversible, (4) no new dependency/service/cost,
  (5) core must-haves are already verified done. List bonuses separately in the
  final report under **Bonus (not asked, easy to remove)** — never mix them into
  the core, never let a bonus delay or break the core.
- No refactoring, renaming, reformatting, or "improving" code outside the task.
- No placeholder, stub, TODO, mock data, or fake success presented as real.
  If something cannot be real yet, say so plainly and mark that R-number open.

### Gate 3 — Overthinker Loop (think hard, then build once)

Before coding, spend real thought — this is where quality is won:

1. **Three approaches** — name them, pick one, say why the other two lose.
2. **Failure modes** — what will break first? Empty input, no network, wrong
   permission, big data, mobile screen, old version, race condition?
3. **User's real success** — what will the user actually click/run/see? Build
   for that path first, not for the architecture diagram.
4. **Hidden requirements** — what did the user not say but obviously needs?
   (error message they can understand, works on their phone, no paid service
   if they have no card, data not lost on restart...)
5. **Kill criteria** — how will you know this approach is dead and must switch?

Write this in 5–10 lines in the ledger. Overthinking on paper is cheap;
overthinking after 500 lines of wrong code is not.

### Gate 4 — Build in verified slices

- Smallest slice first that proves the riskiest part works. Run it. Then grow.
- After each slice: run the relevant check (test/build/curl/screenshot) and
  record the result in the ledger (`templates/progress-ledger.md`).
- **Honest percentage, always:** `completion % = verified must-haves / total
  must-haves`. 7 of 10 verified = 70%, even if you wrote 95% of the code.
  Never round up. Never say "almost done" without the number and what remains.

### Gate 5 — Stuck Protocol (confused? analyse, don't surrender)

When you don't know the next step, or something doesn't work, you are **not**
allowed to stop, guess randomly, or hand the problem back raw. Run this:

1. **Reproduce** — make the failure happen on purpose, smallest case.
2. **Read the actual error** — full message, full stack, the exact line.
   Half-read errors cause half-fixes.
3. **Isolate** — is it my code, the data, the environment, the network, the
   version, the permission? Prove which one with one small test.
4. **Three hypotheses, ranked** — most likely first. Test the cheapest one.
5. **One variable at a time** — change one thing, retest, record. Shotgun
   changes destroy information.
6. **Search before inventing** — codebase first, then official docs, then web.
   Someone has hit this error before; use their fix, adapted, not copied blind.
7. **Switch approach, don't repeat** — same fix failed twice = that approach
   is dead (Gate 3 kill criteria). Pick approach #2. Repeating a failed fix
   with small tweaks is the #1 way agents burn a user's time.
8. **Build the fallback** — if the ideal path is blocked (no API key, no paid
   plan, service down), build the best free/working alternative and state its
   limits plainly. A working 90% with honest limits beats a promised 100%.
9. **Only then escalate** — if truly blocked on something only the user has
   (credential, payment, a decision), bring: what you tried, what each attempt
   proved, the exact one thing you need, and prepared options. Never escalate
   with just "it's not working".

Root cause, not symptom: if you cannot explain *why* it broke in one sentence,
you have not fixed it — you have hidden it.

### Gate 6 — Verification Gate (no evidence = not done)

Before the word "done" appears anywhere:

- Walk the **exact path the user will walk** (same command, same page, same
  button), not a nearby one.
- Run the project's tests/build. If there are none, write the smallest check
  that proves the must-haves, and run it.
- Fill the evidence table in `templates/final-report.md`: each R-number →
  how it was verified → actual result.
- Banned phrases unless followed by evidence: "should work", "probably fixed",
  "mostly done", "I believe", "in theory". Replace with what you ran and saw.
- If any must-have is unverified, the report says **NOT DONE — X%** and lists
  exactly what remains and what you will do next. That honesty is the feature.

### Gate 7 — Overthink Questions (end sharp, not silent)

After delivering, ask the user **3–5 overthink questions** — the questions a
senior teammate would ask to make the result stronger. Pick from
`references/question-bank.md`. Good ones sound like:

- "If 100 people use this at once, should I add rate-limiting now or later?"
- "This works on your phone — do you also need it on desktop, or phone-only?"
- "I kept it free with X; the paid Y would remove limit Z. Worth it later?"
- "What should happen when this fails — silent retry, or show the user?"

Rules: questions come **after** delivery, never as a substitute for it; each
question must be answerable in one line; never ask what the contract already
settled. If the user answers, that becomes the next contract.

## Red flags — if you catch yourself doing these, stop and re-enter the gates

| Red flag | Gate you skipped |
|---|---|
| Writing code before you can state the goal in one line | 1 |
| A new file/dependency that maps to no R-number | 2 |
| First approach that came to mind, no alternatives considered | 3 |
| Big-bang build, nothing run until the end | 4 |
| Same fix attempted a third time | 5 |
| "Done!" with no test/command/screenshot behind it | 6 |
| Ending with "let me know if you need anything" | 7 |
| Reporting % by effort or lines of code | 4 |
| Asking the user something the code/docs could answer | 1, 5 |
| Bonus feature shipped while a must-have is still open | 2 |

## References

- `references/overthink-loop.md` — deeper thinking drills per task type
- `references/stuck-recovery.md` — the stuck protocol, expanded with examples
- `references/scope-guard.md` — bonus-feature judgement, scope-creep cases
- `references/verification.md` — evidence standards per deliverable type
- `references/question-bank.md` — 40+ overthink questions by category
- `references/anti-patterns.md` — half-done agent behaviours and their fixes

## Checker

`scripts/doneforge_check.py` scores a contract/report file: missing sections,
unverified must-haves, banned phrases, bonus mixed into core. Run it before
reporting done:

```bash
python3 scripts/doneforge_check.py templates/final-report.md
```
