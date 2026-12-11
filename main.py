from pathlib import Path

# The line is built from two halves so each half stays easy to tweak.
FIRST = "Restart required to install updates. Your 40 unsaved tabs will be missed."
LAST = "They knew the risks."
LINE = " ".join((FIRST, LAST))

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n")
