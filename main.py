#!/usr/bin/env python3
"""BTC Tomorrow call emitter for make.fun program/v1.

Design note: the thesis is anchored to two checkable tape marks from
2026-12-07/08 — the $48,767 intraday high and the $46,030 open that
launched the bounce — so the invalidation is a level a reader can
verify on any 1-hour chart, not a mood.
"""
import sys
from pathlib import Path

# Gate bounds for this competition (sealed scorer: 1..400 chars).
GATE_MIN = 1
GATE_MAX = 400

CALL = (
    "BTC closes Dec 9 at $49,850: a dovish 25bp Fed cut at 19:00 UTC "
    "forces a short squeeze through the $48,767 Dec 7 high into thin "
    "offers, and this call is dead on any 1-hour close below $46,030."
)


def validate(text: str) -> str:
    """Fail loudly if the call would miss the gate; return it unchanged."""
    if not text.strip():
        raise SystemExit("gate: entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: entry must stay on one line")
    n = len(text)
    if not (GATE_MIN <= n <= GATE_MAX):
        raise SystemExit(f"gate: {n} chars outside {GATE_MIN}..{GATE_MAX}")
    # A sharp call must name its own kill switch; guard the invariant here.
    if "$" not in text or "dead" not in text:
        raise SystemExit("gate: call is missing a priced invalidation")
    return text


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    payload = validate(CALL)
    dest.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: keep the judged bytes exactly the call itself.
    dest.write_text(payload, encoding="utf-8")
    print(f"wrote {len(payload)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
