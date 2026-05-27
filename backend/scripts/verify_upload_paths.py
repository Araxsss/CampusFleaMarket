"""Verify every /upload/ path in DB/data.sql exists under backend/upload."""
import re
from pathlib import Path

backend = Path(__file__).resolve().parent.parent
upload = backend / "upload"
data_sql = backend.parent / "DB" / "data.sql"
text = data_sql.read_text(encoding="utf-8")
paths = sorted(set(re.findall(r"/upload/([\w./-]+\.(?:jpg|jpeg|png|webp))", text, re.I)))
missing = []
for rel in paths:
    dest = upload / rel
    if not dest.exists():
        missing.append(rel)
print("paths", len(paths))
if missing:
    print("MISSING", len(missing))
    for m in missing:
        print(" ", m)
else:
    print("all present")
