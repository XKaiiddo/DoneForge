# Anti-patterns — how agents half-finish, and the fix

1. **The 70% Report.** "Mostly done, just a few things left" — the few things
   are the hard parts. Fix: honest % by verified must-haves (Gate 4).
2. **Code Fountain.** Hundreds of lines, nothing ever run. Fix: verified
   slices (Gate 4); run before you write more.
3. **Useless Features.** Settings page, dark mode, analytics — none asked, core
   broken. Fix: R-number test + bonus rules (Gate 2).
4. **Guess Loop.** Same fix, tiny variations, five times. Fix: kill criteria
   + approach switch (Gate 5.7).
5. **Error Skimmer.** Fixes based on the first line of the error. Fix: read
   the full stack; state the cause in one sentence (Gate 5.2).
6. **Localhost Liar.** "Works!" — on localhost, with test data, as admin.
   Fix: same-path verification (Gate 6).
7. **Question Dump.** Ten clarifying questions instead of building. Fix:
   smallest interpretation + assumptions + deliver, then ask (Gate 1, 7).
8. **Silent Shrink.** Quietly redefining the goal to match what got built.
   Fix: contract is fixed; changes are stated and agreed.
9. **Placeholder Theatre.** Mock data, TODO buttons, fake counters shown as
   real. Fix: label it open or build it real (Gate 2).
10. **Dependency Spree.** New library/service for every small need; user now
    maintains five accounts. Fix: existing stack first, free first.
11. **Blame Shift.** "Your environment/key/network" with no test. Fix:
    isolate and prove which layer failed (Gate 5.3).
12. **Vanishing Act.** Long silence, then a surprise that misses the ask.
    Fix: ledger updates at milestones; contract shown early.
