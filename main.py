import os

ENTRY = """Weighed, not guessed (20.0g)
Top: lemon 0.7g, mint 0.3g. Heart: grapefruit 0.8g, ginger 0.5g. Anchor: cedarwood 0.8g, sandalwood 0.6g, incense 0.3g. Oils total 4.0g; add perfumer's alcohol 16.0g. Batch: 20.0g.
Weigh the anchor first into clean glass, then the heart, citrus and mint last; tare the scale between oils. Pour in half the alcohol, stir 30 seconds, add the rest and stir again. Funnel into a dark spray bottle and label the date. Rest 14 days in a cool cupboard, shake gently daily for the first week.
Patch test: one dab inside the elbow, wait 24 hours. If it itches, burns or reddens, wash it off and do not wear it."""

OILS = {"lemon": 0.7, "mint": 0.3, "grapefruit": 0.8, "ginger": 0.5,
        "cedarwood": 0.8, "sandalwood": 0.6, "incense": 0.3}
ALCOHOL = 16.0


def main():
    oil_total = round(sum(OILS.values()), 1)
    batch = round(oil_total + ALCOHOL, 1)
    assert oil_total == 4.0, oil_total
    assert batch == 20.0, batch
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for note, grams in OILS.items():
        assert f"{note} {grams}g" in ENTRY, note
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, oils {oil_total}g + alcohol {ALCOHOL}g = {batch}g")


if __name__ == "__main__":
    main()
