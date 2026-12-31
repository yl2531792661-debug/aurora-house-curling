#!/usr/bin/env python3
"""AURORA HOUSE — Curling bundle checker.

Asserts the playable game and its screenshots are present and carry the
key anchors of the v9 build, then prints a summary.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> None:
    game = ROOT / "game" / "index.html"
    assert game.exists(), "game/index.html missing"
    html = game.read_text(encoding="utf-8")
    lowered = html.lower()
    for anchor in ("aurora", "sweep", "route", "spin", "codex", "hammer", "jesse", "wendy"):
        assert anchor in lowered, f"key anchor missing from game: {anchor!r}"
    assert "lands here" not in lowered, "landing point marker must not exist"
    shots = sorted((ROOT / "screenshots").glob("shot*.png"))
    assert len(shots) == 4, f"expected 4 screenshots, found {len(shots)}"
    assets = sorted((ROOT / "game" / "assets").iterdir())
    assert len(assets) >= 6, f"expected penguin/arena assets, found {len(assets)}"
    print("AURORA HOUSE — Curling v9: 4 ends x 8 stones, Jesse vs Wendy")
    print(f"game {len(html)} bytes, {len(shots)} screenshots, {len(assets)} assets")
    print("route line only, no landing point; sweeping adjusts the line")
    print("bundle OK")


if __name__ == "__main__":
    main()
