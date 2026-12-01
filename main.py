"""Write the generated entry to the configured output file."""

import os
from pathlib import Path


ENTRY_MESSAGE = "I take in the family's dirtiest secrets daily and come out cleaner than anyone. They still call me 'just a machine.'"
output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) if "MAKEFUN_OUTPUT_DIR" in os.environ else Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)

with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as output_file:
    output_file.write(ENTRY_MESSAGE + "\n")
