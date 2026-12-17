"""make.fun entry: writes the entry text to /output/entry.txt.

The entry is the text a houseplant sends after a week without water. It is
built as three escalating beats that only work after neglect: the plant has
dried to "crunch", the drought-proof cactus has taken its sunny spot, and
the succulents have agreed to testify against the owner — wounded dignity
curdling into quiet menace, with the punchline landing last.

Falls back to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, or to
output/entry.txt when /output is not writable (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = "Hey, day 7 without water: I'm mostly crunch, the cactus took my sunny spot, and the succulents have agreed to testify against you."

LIMIT = 160


def validate_entry(text: str) -> str:
    """Self-check the entry against the gate and the judge brief.

    Gate: UTF-8 text of 1..160 characters, not only white space, one line.
    Brief: a houseplant texting its owner after a week without water, so the
    line must name the neglect ("day 7" / "water"), speak in the plant's own
    voice to the owner ("you"), and keep its drought-specific punchline
    (the cactus thriving while the succulents testify).
    """
    cleaned = text.strip()
    assert cleaned == text, "entry must not have leading/trailing whitespace"
    assert 1 <= len(cleaned) <= LIMIT, f"entry length {len(cleaned)} outside 1..{LIMIT}"
    assert cleaned.encode("utf-8"), "entry must be non-empty UTF-8 text"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be one line"
    lowered = cleaned.lower()
    assert "day 7" in lowered and "water" in lowered, "week of neglect must be explicit"
    assert "you" in lowered, "the text must address the owner who forgot"
    assert "cactus" in lowered and "testify" in lowered, "punchline beats must stay"
    assert cleaned.endswith((".", "!", "?")), "entry should read as a finished text"
    return cleaned


def main() -> None:
    text = validate_entry(ENTRY)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out = None
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            out = "/output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            os.makedirs("output", exist_ok=True)
            out = "output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
