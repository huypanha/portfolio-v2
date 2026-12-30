import datetime
import json
from collections import defaultdict
from pathlib import Path

entries = json.loads(Path("/tmp/heatmap.json").read_text())
counts = defaultdict(int)

for entry in entries if isinstance(entries, list) else []:
    timestamp = int(entry.get("timestamp") or 0)
    if not timestamp:
        continue
    key = datetime.datetime.fromtimestamp(timestamp, datetime.UTC).date().isoformat()
    counts[key] += int(entry.get("contributions") or 0)

Path("data/contributions.json").write_text(
    json.dumps(dict(sorted(counts.items())), separators=(",", ":"))
)
