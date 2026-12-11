import pathlib as pl

# Two halves, one space between them.
lead = "★★★★☆ — Warm lap, great snacks, but the human hogs the bed and fires up the vacuum monster daily."
trail = "Still, the belly rubs keep me coming back."
line = " ".join((lead, trail))

target = pl.Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n")
