import pathlib as pl

# Two halves, one space between them.
lead = "Restart required to install updates. Your 40 unsaved tabs will be missed."
trail = "They knew the risks."
line = " ".join((lead, trail))

target = pl.Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(line + "\n")
