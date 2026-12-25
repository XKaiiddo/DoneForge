# Verification — evidence standards

Claim only what you checked, the way the user will use it.

| Deliverable | Minimum evidence |
|---|---|
| Bug fix | Failing case reproduced before, passes after; related tests run |
| Feature | User path walked end to end; edge input tried once |
| Website/UI | Page loads (200), screenshot on mobile width, buttons clicked |
| API | Real request + real response shown, error case tried |
| Bot | Live command answered; restart survives; bad input handled |
| Script/CLI | Run on real input, output shown, rerun is safe (idempotent) |
| Deploy | Public URL fetched from outside, not just localhost |
| Data change | Before/after counts, backup exists, rollback stated |

## Rules

- **Same path rule:** verify the exact route the user takes. Localhost working
  does not prove the public URL works. Your test account working does not
  prove a new user works.
- **Fresh eyes rule:** re-read the contract after building. Agents drift;
  the contract does not.
- **Numbers rule:** report counts, times, status codes, test totals
  ("35/35 tests", "200 x3", "loss 5.64 → 2.49"), not adjectives.
- **Failure honesty:** a failed check reported plainly builds more trust than
  a hidden one. State what failed, what it blocks, what you do next.
- **No fake proof:** never invent test results, screenshots, users, or
  metrics. If you could not verify, that R-number stays open.
