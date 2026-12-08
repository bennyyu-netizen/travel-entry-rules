"""Refresh data/ from the published CSVs on the site, so this copy matches the site exactly.

    python sync.py    # downloads the CSVs, rewrites data/SHA256SUMS, prints what changed
"""
import hashlib, urllib.request
from pathlib import Path

URLS = ["https://tripplanclear.com/data/entry-rules.csv", "https://tripplanclear.com/data/travel-authorization-fees.csv"]
d = Path(__file__).parent / "data"
d.mkdir(exist_ok=True)
sums = []
for u in URLS:
    body = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "open-data-sync"}), timeout=60).read()
    f = d / u.rsplit("/", 1)[1]
    old = f.read_bytes() if f.exists() else None
    f.write_bytes(body)
    sums.append(f"{hashlib.sha256(body).hexdigest()}  {f.name}")
    print(f"{f.name}: {'unchanged' if old == body else 'updated'} ({len(body):,} bytes)")
(d / "SHA256SUMS").write_text("\n".join(sums) + "\n", encoding="utf-8")
