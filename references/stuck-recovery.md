# Stuck Protocol — expanded

You are stuck when: you do not know the next step, an error makes no sense,
or the same fix keeps failing. Stuck is a state to *process*, not a verdict.

## The ladder (climb in order, record each rung in the ledger)

1. **State it precisely.** "Login fails" → "POST /login returns 500 only when
   password contains `&`, stack points at auth.py:42." Precision is half the fix.
2. **Reproduce small.** Strip away everything until the failure is 5 lines /
   1 command. If you cannot reproduce it, you cannot verify a fix.
3. **Read, don't skim.** Full error, full logs, the actual config file on
   disk (not the one you *think* is there), versions (`--version` everything).
4. **Bisect.** When did it last work? What changed since? `git log`, diff,
   disable half the system, comment half the code. Binary search beats staring.
5. **Hypotheses x3.** Write three causes, ranked. For each: "If this is the
   cause, then test T will show X." Run T. Kill hypotheses with evidence.
6. **Search.** Codebase → official docs → error message verbatim on the web.
   Adapt proven fixes; understand *why* they work before applying.
7. **One variable.** Change one thing. Retest. Record. Repeat.
8. **Switch approach.** Two failures of the same approach = dead. Go back to
   Gate 3, take approach #2. Sunk cost is not a strategy.
9. **Fallback build.** Ideal path blocked? Ship the best working alternative
   (free tier, manual step automated halfway, local instead of cloud) with
   limits stated in one honest line.
10. **Escalate properly.** Only for: credentials/OTP, payment, irreversible
    choice, or information only the user has. Bring attempts + evidence +
    the exact ask + options. Example: "Tried A (proved X), B (proved Y).
    Blocked only on the API key. Paste it in the secure box, or I switch to
    free provider Z with limit W — which one?"

## Confusion about *what to build* (not how)

- Re-read the user's exact words. Underline verbs and numbers.
- Build the smallest interpretation, show it working, then ask the overthink
  questions. A working small thing teaches more than ten clarifying questions.
- If two interpretations differ hugely in cost, present both with effort and
  let the user pick — with your recommendation first.

## Anti-patterns while stuck

- Random tweaks hoping one lands ("try-catch and pray").
- Reinstalling/recreating everything before isolating the cause.
- Blaming the user/environment without a test proving it.
- Quietly reducing the goal so the current state counts as "done".
- Reporting progress ("working on it") with no new evidence.
