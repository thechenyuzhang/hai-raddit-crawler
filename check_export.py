"""Cross-check the October CSV exports against their own headers and the run summary."""
import csv
import re
from pathlib import Path

folder = Path("data")
total = 0
files = sorted(folder.glob("*_posts_20251014_*.csv"))
for path in files:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        header = [next(stream) for _ in range(4)]
        count = int(header[1].split(":")[1])
        rows = csv.DictReader(stream)
        if "id" not in rows.fieldnames or sum(1 for _ in rows) != count:
            raise ValueError(f"Count or schema mismatch in {path.name}")
        total += count
report = (folder / "scraping_summary_20251014_201057.txt").read_text()
if (int(re.search(r"TOTAL POSTS COLLECTED: (\d+)", report)[1]) != total
        or int(re.search(r"TOTAL SUBREDDITS: (\d+)", report)[1]) != len(files)):
    raise ValueError("Run totals disagree with the exports")
print(f"{len(files)} community files, {total:,} post rows")
