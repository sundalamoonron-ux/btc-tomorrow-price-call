#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a one-sentence BTC call for tomorrow (9 Dec 2026) to
/output/entry.txt: direction, key catalyst, exact invalidation level.

Basis (checked live, 8 Dec 2026 ~00:36 UTC): BTC ~$47,500, rebounding
from the Saturday $40,875 washout low (+7.8% on 6 Dec, +2.4% on 7 Dec,
broke above $48,000 intraday) on the Anthropic-OpenAI statement and
short covering. $50,000 is the published bullish trigger; $45,850 is
the 7 Dec low.
"""

import os

CALL = (
    "Tomorrow BTC breaks $50,000 as shorts keep covering the $40,875 "
    "washout and the Anthropic\u2013OpenAI rebound carries momentum "
    "buyers through the round number; the call is dead on a daily "
    "close below $45,850."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 400, f"gate: {len(text)} chars, need 1-400"
    assert text.strip(), "gate: entry must not be only whitespace"
    # Judge brief: one or two sentences only.
    sentences = [s for s in text.replace(";", ".").split(".") if s.strip()]
    assert 1 <= len(sentences) <= 2, f"gate: {len(sentences)} sentences, need 1-2"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
