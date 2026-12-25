# Example 3 — Stuck: "I don't know the next step"

**User:** "Deploy my site. Free only."

**Weak agent:** Tries one platform, hits a card-required wall, retries the
same signup twice, then reports "deployment failed, card required."
The user has no card. Task dead at 40%.

**DoneForge agent:**
- Contract notes the hidden requirement: user has no credit card → free route
  only, stated upfront.
- Overthink loop: three free hosts compared before touching anything;
  kill criteria: "if it asks for a card, switch immediately".
- First host demands a card → kill criteria fires → switches immediately,
  no retry loop. Deploys on the free host.
- Verifies the *public* URL from outside (200), not localhost.
- Honest limit stated: "Free plan includes X bandwidth/month; beyond that
  the site will slow down."
- Overthink questions: "Add a custom domain?" / "If traffic grows, consider
  a paid plan or stay free?"
