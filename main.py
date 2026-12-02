#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, 1-140 chars, UTF-8.

Entry text: galon water cures thirst for Rp3.000; 2 a.m. tears make Budi
realise — one is bought, the other is paid for over seven years.
"""

import os

ENTRY = "Tidak sama: air galon Rp3.000 menghilangkan haus, air mata jam 2 pagi membuat Budi sadar — yang satu dibeli, yang satu dibayar tujuh tahun."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
