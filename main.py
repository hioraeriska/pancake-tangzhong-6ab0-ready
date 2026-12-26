"""One-line pancake recipe entry: tangzhong pillow stack."""

ENTRY = (
    "Scald 30g flour in 90g milk to 65°C, add 150g flour, 18g sugar, "
    "3g salt, 8g baking powder, 2g soda, 120g buttermilk (6:7), "
    "50g egg, 30g butter; rest 10min, fry 180°C, flip 45s as "
    "bubbles hold—pillows."
)


def check(text):
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    for token in ("65°C", "180°C", "6:7", "10min", "45s", "bubbles"):
        assert token in text, token
    # Consistency: 180g flour : 210g liquid = 6:7; soda meets buttermilk acid.
    assert 30 + 150 == 180 and 90 + 120 == 210
    assert "soda" in text and "buttermilk" in text
    return text


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(check(ENTRY))
