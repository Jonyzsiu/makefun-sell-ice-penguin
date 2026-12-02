#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single pitch line (<=199 characters) to /output/entry.txt
and prints it. Deterministic: the same line every run, no network,
no randomness, standard library only.
"""

import os

PITCH = (
    "Your iceberg is melting, your landlord is a leopard seal, "
    "and your last cube came from a puddle. Trade up: glacier "
    "ice, vintage 10,000 BC \u2014 the only cube with a waiting "
    "list and a dress code."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 199, f"pitch is {len(PITCH)} chars"
    assert PITCH.strip() == PITCH
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
