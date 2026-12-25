# Example 1 — The 70% bug fix, done the DoneForge way

**User:** "Login breaks when the password contains &. Fix it."

**Weak agent:** Changes escaping in one place, says "should be fixed now",
never tests `&`, breaks passwords with `+` instead. 70% and lying.

**DoneForge agent:**
- Contract: R1 login works with `& + % #` in password; R2 normal login still
  works; R3 wrong password still rejected. Done = three real login attempts.
- Reproduces first: `&` → 500, stack at auth parsing. Root cause in one
  sentence: body parsed manually instead of using the framework parser.
- Fixes the parser, not the symptom. No extra files touched (R-number test).
- Evidence table: `&` login 200, normal 200, wrong password 401.
- Bonus: none. Overthink questions: "Rate-limit login attempts now, or
  later?" / "Forgot-password flow next, or not yet?"
