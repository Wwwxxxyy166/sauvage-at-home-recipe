import os

MAX_CHARS = 1000


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}")
    return text

ENTRY = "Inspired-by home Sauvage, 10 ml at 15%: concentrate 1.5 ml - Calabrian bergamot oil 0.45 ml, lavender oil 0.30 ml, Sichuan pepper CO2 0.08 ml, star anise oil 0.04 ml, geranium oil 0.08 ml, ambroxan 0.45 g, vanilla absolute 0.05 ml, hedione 0.05 ml. Order: dissolve the ambroxan in 2 ml perfumer's alcohol (96% ethanol) in a glass vial, warmed gently; add vanilla, hedione, lavender, geranium, pepper, anise, and the bergamot last. Swirl, seal, rest dark 48 hours, then top to 10 ml with ethanol for a 15% eau de parfum. Macerate 3 weeks dark and cool, swirling every few days; the pepper softens and the ambroxan turns salty-sweet. Rest one more week after dilution before wearing. Safety: patch test on the inner arm for 24 hours, keep away from flame (ethanol is flammable), mix with ventilation, use glass not plastic, store upright away from sunlight and heat. An original home blend from public notes, not the commercial formula."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(validate(ENTRY))
