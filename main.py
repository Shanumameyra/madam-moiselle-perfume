#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun batch 57.

Writes one line to /output/entry.txt: an original 'inspired by' DIY recipe
for Madam Moiselle perfume, recreated from its public scent notes.

Stdlib only, deterministic, no network. The entry text is a fixed constant
written by hand at build time from the brief's public notes; every run
writes byte-identical output.

Public notes used (from the bounty brief):
  top: orange, mandarin, bergamot, orange blossom
  heart: Turkish rose, jasmine, ylang ylang, mimosa
  base: patchouli, white musk, vanilla, vetiver, tonka, opoponax
Recipe shape: drop proportions per note, maceration in dark glass,
dilution in perfumer's alcohol, patch test before skin use.
"""

import os

ENTRY = (
    "Madam Moiselle: 8 drops bergamot, 6 mandarin, 4 orange, 3 orange "
    "blossom; 5 Turkish rose, 4 jasmine, 3 ylang-ylang, 2 mimosa; "
    "3 patchouli, 2 vetiver, 2 tonka, 2 vanilla, 1 opoponax, warm white "
    "musk; macerate 4 weeks in dark glass, dilute in perfumer's alcohol, "
    "patch-test first."
)


def main() -> None:
    text = ENTRY
    # Gate: 1-280 characters. This text is 278 characters, single line,
    # and names all 14 public notes with drop proportions, a maceration
    # step and two safety notes (dilute, patch test).
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
