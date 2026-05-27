"""Download a campus second-hand themed bg from Sogou for admin login page."""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
REFERER = "https://pic.sogou.com/"

QUERIES = [
    "校园 跳蚤市场 二手交易",
    "校园 二手 闲置 市场",
    "大学 跳蚤市场 摊位",
    "校园 二手 书籍 摆摊",
]

DEST = Path(__file__).resolve().parent.parent / "upload" / "admin_login_bg.jpg"


def fetch_html(query: str) -> str:
    q = urllib.parse.quote(query)
    url = f"https://pic.sogou.com/pics?query={q}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": UA,
            "Referer": REFERER,
            "Accept-Language": "zh-CN,zh;q=0.9",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def extract_urls(html: str) -> list[str]:
    found: list[str] = []
    marker = "window.__INITIAL_STATE__="
    pos = html.find(marker)
    if pos >= 0:
        start = pos + len(marker)
        try:
            data, _end = json.JSONDecoder().raw_decode(html[start:])
        except json.JSONDecodeError:
            data = None
        if data is not None:
            blob = json.dumps(data, ensure_ascii=False)
            found = list(
                dict.fromkeys(
                    re.findall(
                        r'https?://[^"\'\\s<>]+?\.(?:jpg|jpeg|png|webp)(?:\?[^"\'\\s<>]+)?',
                        blob,
                        re.I,
                    )
                )
            )
            found = [
                u
                for u in found
                if "logo" not in u.lower() and "//pic.sogou.com/n" not in u
            ]
            if found:
                return found[:40]
    pat = re.compile(
        r"https://[a-zA-Z0-9_.-]+\.(?:sogoucdn|img01|img02|img03|cnc)\.[a-z.]+[^\s\"'<>]+?(?:jpg|jpeg|png|webp)",
        re.I,
    )
    for m in pat.finditer(html):
        u = m.group(0)
        if "logo" not in u.lower() and u not in found:
            found.append(u)
    if len(found) < 3:
        for m in re.finditer(r"https://[^\"\s<>]+?(?:jpg|jpeg|png|webp)", html, re.I):
            u = m.group(0)
            if u not in found and "logo" not in u.lower():
                found.append(u)
    return found[:30]


def download(url: str, dest: Path) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "Referer": REFERER},
    )
    try:
        with urllib.request.urlopen(req, timeout=35) as r:
            data = r.read()
    except Exception as e:
        print("  download failed", e, file=sys.stderr)
        return False
    if len(data) < 30000:
        return False
    if data[:4] == b"<htm" or b"<!DOC" in data[:20]:
        return False
    dest.write_bytes(data)
    return True


def main():
    if DEST.exists() and DEST.stat().st_size > 50000:
        print("[skip] already exists:", DEST)
        return
    for q in QUERIES:
        print("[fetch]", q)
        try:
            html = fetch_html(q)
        except Exception as e:
            print("  html fail", e, file=sys.stderr)
            time.sleep(3)
            continue
        urls = extract_urls(html)
        for u in urls:
            if download(u, DEST):
                print("  ->", DEST, DEST.stat().st_size)
                return
        time.sleep(2.5)
    print("[fail] no image saved", file=sys.stderr)
    sys.exit(1)


if __name__ == "__main__":
    main()
