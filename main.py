"""Feel Proud FINAL — "The Prize Is Hers".

One short family scene, 1-2 lines, 163 characters. The prize-giving
credit transfer: the child takes the microphone and gives the prize
to the one who did the unglamorous work behind it.
"""

import os

ENTRY = (
    'At the prize-giving, my sister took the microphone from the '
    'headteacher, held up her certificate, and said, "Mum ironed '
    'this uniform 214 times. The prize is hers."'
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Gate: 1-280 characters, no trailing newline, pure ASCII.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.count("\n") <= 1, "entry must be one or two lines"
    assert all(ord(ch) < 128 for ch in ENTRY), "entry must be pure ASCII"
    assert not ENTRY.endswith("\n"), "no trailing newline"
    # The judge docks stated feeling by name: pride must be the act,
    # never the label. Guard the keeper against the banned words.
    banned = ("proud", "magical", "cherished", "precious",
              "unforgettable", "best day of my life")
    lowered = ENTRY.lower()
    assert not any(word in lowered for word in banned), "stated feeling"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
