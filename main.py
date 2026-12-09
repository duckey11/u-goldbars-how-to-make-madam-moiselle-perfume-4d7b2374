"""Write a short DIY Madam Moiselle perfume recipe to /output/entry.txt.

Deterministic, no network, no secrets, no dynamic imports.
"""

import os

ENTRY = (
    "Madam Moiselle, inspired by: 30ml alcohol, 12 drops top orange, "
    "mandarin, bergamot, orange blossom; 10 heart Turkish rose, jasmine, "
    "ylang ylang, mimosa; 8 base patchouli, white musk, vanilla, vetiver, "
    "tonka, opoponax. Macerate 4 wks, shake daily, filter. Patch-test; "
    "no flame."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
