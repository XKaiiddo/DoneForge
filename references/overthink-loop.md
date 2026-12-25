# Overthinker Loop — think hard before building

Overthinking is not worrying. It is simulating the future cheaply, on paper,
before reality charges you for it in debugging time.

## The 10 questions (answer in the ledger, 1 line each)

1. What does the user actually want to *feel/achieve*, beyond the literal ask?
2. What is the smallest version that would already make them say "yes, this"?
3. Three approaches? Which wins on: time, reliability, cost, simplicity?
4. What breaks first in production / on their phone / with real data?
5. What input will a real user give that I am not expecting? (empty, huge,
   wrong language, double-click, back button, refresh mid-action)
6. What happens with no network, no permission, expired token, full disk?
7. What existing code/config in this project already solves part of this?
8. What am I assuming about versions, OS, browser, plan limits? Verified?
9. If this fails at 2am, what does the user see? Is that acceptable?
10. How will I *prove* it works — exact command/click/screenshot?

## Per task type

- **Bug fix:** reproduce first; find the commit/change that introduced it if
  possible; ask "why did tests not catch this?" and add that test.
- **New feature:** who is it for, what do they do today without it, what is
  the one screen/command that matters, what can be cut from v1?
- **UI:** mobile first, one primary action per screen, loading/empty/error
  states are features, not afterthoughts. Screenshot it — your eyes lie less
  than your imagination.
- **API/backend:** auth, rate limit, validation, error shape, idempotency
  (what if the same request arrives twice?).
- **Bot/automation:** what if it runs twice, crashes mid-way, gets banned/
  rate-limited, or the user sends garbage? State must survive restart.
- **Data/script:** dry-run mode, backup before destructive steps, print what
  it did, resumable after interruption.

## Kill criteria examples

- "If approach A needs a paid key the user does not have → switch to B."
- "If the library is unmaintained / fails install twice → drop it, write the
  30 lines myself."
- "If I cannot reproduce the bug in 3 tries → add logging, ship that, ask for
  the log — do not guess-fix."
