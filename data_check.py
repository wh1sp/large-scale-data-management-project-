import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent
files = {
    "users.csv": 100, "character_race.csv": 100, "character_type.csv": 100,
    "item_types.csv": 100, "item_rarities.csv": 100, "characters.csv": 100,
    "items.csv": 100, "inventory.csv": 100,
}
counts = {}
for filename, minimum in files.items():
    with (ROOT / "data" / filename).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    counts[filename] = len(rows)
    assert len(rows) >= minimum, f"{filename}: {len(rows)} rows (<{minimum})"
print("CSV row counts:", counts)

def ids(filename, field):
    with (ROOT / "data" / filename).open(newline="", encoding="utf-8") as f:
        return {int(row[field]) for row in csv.DictReader(f)}
users = ids("users.csv", "user_id")
races = ids("character_race.csv", "race_id")
classes = ids("character_type.csv", "type_id")
types = ids("item_types.csv", "item_type_id")
rarities = ids("item_rarities.csv", "rarity_id")
characters = ids("characters.csv", "character_id")
items = ids("items.csv", "item_id")
with (ROOT / "data" / "characters.csv").open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        assert int(row["user_id"]) in users
        assert int(row["race_id"]) in races
        assert int(row["type_id"]) in classes
with (ROOT / "data" / "items.csv").open(newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        assert int(row["item_type_id"]) in types
        assert int(row["rarity_id"]) in rarities
with (ROOT / "data" / "inventory.csv").open(newline="", encoding="utf-8") as f:
    pairs = set()
    for row in csv.DictReader(f):
        assert int(row["character_id"]) in characters
        assert int(row["item_id"]) in items
        pair = (int(row["character_id"]), int(row["item_id"]))
        assert pair not in pairs, f"Duplicate inventory character/item: {pair}"
        pairs.add(pair)
print("Referential checks passed.")
