#!/usr/bin/env python3
"""Bitcoin Price Call entry: one definite BTC/USD forecast for
21:00 WIB (14:00 UTC) on 5 December 2026.

The forecast text is embedded: the grading sandbox has no network,
so the program writes a fixed, deterministic string to
/output/entry.txt. Only the Python standard library is used.
"""

import os

FORECAST = (
    "BTC $49,850 at 21:00 WIB 5 Dec. After a -13% flush to $50,091 on "
    "US quantum-encryption warnings and $2.64B liquidations, sellers "
    "still own the tape and $50k support cracks overnight. Wrong if "
    "BTC reclaims $52,000 - then the flush is done."
)


def main() -> None:
    text = FORECAST.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "forecast must be 1-280 characters, got %d" % len(text)
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Determinism guard: read the file back and refuse to finish
    # unless it is byte-for-byte the forecast we intended to write.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("entry.txt does not match the forecast")


if __name__ == "__main__":
    main()
