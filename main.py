#!/usr/bin/env python3
"""Launcher/checker for AURORA HOUSE — Curling.

The game itself is a single offline HTML file (game/index.html).
This script verifies the bundle is intact and tells you how to play.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent
GAME = ROOT / "game" / "index.html"


def main() -> None:
    assert GAME.is_file(), f"missing game file: {GAME}"
    html = GAME.read_text(encoding="utf-8", errors="replace")
    assert len(html) > 10_000, f"game file suspiciously small: {len(html)} chars"

    lowered = html.lower()
    for anchor in ("aurora", "sweep", "forecast", "spin", "codex"):
        assert anchor in lowered, f"key anchor missing from game: {anchor!r}"

    shots = sorted((ROOT / "screenshots").glob("shot*.png"))
    assert len(shots) == 4, f"expected 4 screenshots, found {len(shots)}"

    print("AURORA HOUSE — Curling: bundle OK")
    print(f"  game file : {GAME.relative_to(ROOT)} ({GAME.stat().st_size} bytes)")
    print("  match     : 4 ends x 8 stones per side, AI opponent, settlement ledger")
    print("  controls  : mouse aim + forecast line, hold/release throw, Q/E spin, Space sweep")
    print(f"  play      : open {GAME} in any browser (offline, no dependencies)")


if __name__ == "__main__":
    main()
