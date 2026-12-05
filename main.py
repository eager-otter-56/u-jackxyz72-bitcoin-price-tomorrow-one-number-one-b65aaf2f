#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes one exact BTC price call for the Binance BTC/USDT daily close at
00:00 UTC on the day after the entry deadline (Dec 7 close), plus one
sentence of concrete reasoning, to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
import stat

ENTRY = (
    "Dec 7 close: $40,000. The post-quantum flush broke $42,000 on Dec 5 "
    "and wiped $1.8B of longs, and with the $40,833 low already tested "
    "the slide closes at the $40,000 shelf."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 280, f"gate: {len(text)} chars, need 1-280"
    assert text.strip(), "gate: entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read back and verify the written file byte-for-byte.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "mode must be 0644"


if __name__ == "__main__":
    main()
