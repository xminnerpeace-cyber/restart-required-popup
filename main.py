from pathlib import Path

ENTRY = "Restart required: we will reopen all 40 tabs except the one with the answer."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
# End of entry — restart popup in /output/entry.txt, 1 to 199 chars
