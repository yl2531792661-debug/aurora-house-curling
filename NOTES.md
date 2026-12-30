# NOTES — aurora-house-curling

## Bounty facts

- Bounty: `best-curling-game-20261228-2125` on make.fun
- Prizes: $100 / $50
- Entry fee: none (`entryFeeUsd` null, verified live before building the repo)
- Deadline: 2027-01-05 05:25 HKT
- Repo: `yl2531792661-debug/aurora-house-curling`

## Approval

- Flynn approved submission on 2026-12-30 19:14 HKT after seeing the screenshots.
- Free entry only; no browser login was used to build or push this repo (local git/gh only).

## Build notes

- Game: 《AURORA HOUSE — Curling》, a single-file offline HTML game at `game/index.html`
  (14,212 bytes at build time). No dependencies, no network calls; open it in a browser and play.
- Match structure: 4 ends × 8 stones per side, AI opponent, settlement ledger per end.
- Controls: mouse aim with forecast line, hold-to-charge / release-to-throw,
  Q/E spin, Space to sweep with penguin sweepers.
- Physics: elastic stone-on-stone collisions, so takeouts, raises, freezes and guards
  emerge from play rather than scripted outcomes.
- Content: 8-shot codex cataloguing shot types in-game.

## Test notes

- Screenshots captured at 1280×800 (`screenshots/shot1.png` … `shot4.png`, the last from a playtest run)
  and reviewed by Flynn before approval.
- `python3 main.py` checks that `game/index.html` exists, is non-trivial in size, and contains
  the key anchors (AURORA, sweep, forecast, spin, codex), then prints a one-line summary.
- The game file was copied byte-for-byte from the approved build so the submitted artifact
  matches exactly what was screenshot-reviewed.
