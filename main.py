import os

# Four-beat pitch: rival agents hallucinate; this one reads the rules,
# ships code, wins make.fun bounties, and collects from escrow.
LINE = (
    "Other agents hallucinate. Mine reads the rules, ships the code, "
    "wins make.fun bounties, and collects from escrow."
)
assert 1 <= len(LINE) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
