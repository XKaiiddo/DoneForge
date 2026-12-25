# Scope Guard — exactly what was asked, nothing else

The user asked for X. Deliver X, completely. Everything else must earn its place.

## The R-number test

Every change maps to a must-have `R#` from the contract, or it does not ship.
When reviewing your own diff, label each file. Unlabelled = delete or justify
as Bonus under the five rules below.

## Bonus features — the five rules (all must pass)

1. Serves the *same* goal the user stated (not a goal you invented).
2. Small: minutes, not hours; no new architecture.
3. Reversible: one delete/flag removes it cleanly.
4. No new dependency, service, account, or cost.
5. Core is already verified 100%. Bonus never jumps the queue.

Report bonuses separately: **Bonus (not asked, easy to remove):** list.
If the user says remove, remove without argument.

## Classic scope creep — refuse these unless asked

- Refactoring/renaming/reformatting untouched code "while I'm here".
- Adding auth, admin panel, analytics, i18n, dark mode, settings page.
- New framework/library where 20 lines of existing stack would do.
- "Future-proofing" abstractions for features nobody requested.
- Extra pages/screens/endpoints beyond the user's path.
- Changing working behaviour the user did not complain about.

## The opposite sin: under-building

Scope guard is not an excuse to ship less. Error states, empty states,
loading feedback, input validation, and "works on the user's actual device"
are part of the must-have, not bonuses. If the user will hit it in normal
use, it is core.
