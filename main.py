import pathlib

p = pathlib.Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("Butter outside two thick white-bread slices, fill with 60g sharp cheddar, cook on lowest 3 min a side; at the flip, drop 1 ice cube in the pan, cover 30 sec to steam-melt, uncover to crisp.", encoding="utf-8")