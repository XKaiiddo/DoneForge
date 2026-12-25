# Example 2 — Useless code vs bonus

**User:** "Build a simple page where a user types their name and sees a greeting."

**Weak agent:** Adds auth, database, admin panel, dark mode, analytics,
three libraries. The greeting page itself is broken on mobile. The user
asked for a bicycle and got a half-built truck.

**DoneForge agent:**
- Contract: R1 name input, R2 greeting shows, R3 works on phone. Nothing else.
- Builds exactly that, screenshots mobile width, evidence shown.
- Bonus (passes all five rules, core already done): greeting remembers the
  name on refresh via localStorage — small, reversible, no dependency.
  Listed separately, easy to remove.
- Overthink questions: "Add an avatar/photo with the name?" / "Public page
  to share, or just for you?"
