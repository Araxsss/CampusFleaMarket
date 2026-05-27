"""
Front carousel & banner JPEGs → backend/upload/ (matches Vue getImageUrl('/upload/…')).

Unsplash License: https://unsplash.com/license — parameters w=2400&q=90 per manual-front-banner-images.

Approx. source pages (search by photo id on unsplash.com):
  1517245386807 teamwork desk | 1497633762265 books | 1507842217343 library
  1534452203293 parcels/shopping | 1574629810360 headphones | 1486312338219 typing
  1541339907198 city buildings | 1607082349566 online order | 1540575467063 conference rows
"""
from __future__ import annotations

import sys
import time
import urllib.request
from pathlib import Path

from PIL import Image

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
QS = "?auto=format&fit=crop&w=2400&q=90&fm=jpg"

JOBS = [
    ("banner_home1.jpg", "photo-1517245386807-bb43f82c33c4"),
    ("banner_home2.jpg", "photo-1497633762265-9d179a990aa6"),
    ("banner_home3.jpg", "photo-1507842217343-583bb7270b66"),
    ("banner_list.jpg", "photo-1534452203293-494d7ddbf7e0"),
    ("banner_detail.jpg", "photo-1574629810360-7efbbe195018"),
    ("banner_user.jpg", "photo-1486312338219-ce68d2c6f44d"),
    ("banner_login.jpg", "photo-1541339907198-e08756dedf3f"),
    ("banner_category.jpg", "photo-1607082349566-187342175e2f"),
    ("banner_notice.jpg", "photo-1540575467063-178a50c2df87"),
]


def main() -> None:
    upload = Path(__file__).resolve().parent.parent / "upload"
    upload.mkdir(parents=True, exist_ok=True)
    for i, (name, pid) in enumerate(JOBS):
        url = f"https://images.unsplash.com/{pid}{QS}"
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
        except Exception as e:
            print("FAIL", name, e, file=sys.stderr)
            continue
        if len(data) < 15000:
            print("WARN small bytes", name, len(data), file=sys.stderr)
        dest = upload / name
        dest.write_bytes(data)
        try:
            im = Image.open(dest)
            w, h = im.size
            print(f"{name}\t{w}x{h}\t{len(data)}")
            if w < 1280:
                print("  ERROR width < 1280", file=sys.stderr)
            elif w < 1920:
                print("  note: width < 1920 (acceptable per skill if noted)", file=sys.stderr)
        except Exception as e:
            print("PIL", name, e, file=sys.stderr)
        if i < len(JOBS) - 1:
            time.sleep(1.1)


if __name__ == "__main__":
    main()
