import os

ENTRY = "Good Girl-inspired (not the original), 30g: almond oil 24g, coffee absolute 1.2g, tuberose absolute 0.9g, jasmine sambac absolute 0.9g, tonka absolute 0.9g, cacao absolute 0.6g, vanilla absolute 1.5g. Warm the oil, stir in cacao and coffee, add tonka and vanilla, then tuberose and jasmine; bottle, shake daily, macerate 14 days in the dark. Patch-test a drop on the inner elbow for 24 hours first; stop if it itches or reddens."


def validate(text):
    assert 1 <= len(text) <= 1000, "entry must be at most 1000 characters"
    for note in ("almond", "coffee", "tuberose", "jasmine sambac", "tonka", "cacao", "vanilla"):
        assert note in text.lower(), f"missing note: {note}"
    assert "macerate" in text.lower() and "patch-test" in text.lower()
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
