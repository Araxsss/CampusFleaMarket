"""One-off: search Sogou pic HTML, extract CDN URLs, download to upload/."""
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
    """Parse Sogou pic __INITIAL_STATE__ JSON, extract image URLs (often third‑party CDN in results)."""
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
    # Legacy: raw HTML regex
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
        headers={
            "User-Agent": UA,
            "Referer": REFERER,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=35) as r:
            data = r.read()
    except Exception as e:
        print("  download failed", e, file=sys.stderr)
        return False
    if len(data) < 1500:
        print("  too small", len(data), file=sys.stderr)
        return False
    # crude HTML check
    if data[:4] == b"<htm" or b"<!DOC" in data[:20]:
        print("  html not image", file=sys.stderr)
        return False
    dest.write_bytes(data)
    return True


def main():
    root = Path(__file__).resolve().parent.parent
    upload = root / "upload"
    manifest = root / "sogou_manifest.json"
    jobs = json.loads(manifest.read_text(encoding="utf-8"))
    # jobs: [{"file": "cat_book.jpg", "query": "..."}, ...]
    ok, fail = 0, 0
    for i, job in enumerate(jobs):
        fn = job["file"]
        q = job["query"]
        dest = upload / fn
        if dest.exists() and dest.stat().st_size > 1500:
            print("[skip]", fn)
            ok += 1
            continue
        print("[fetch]", fn, "|", q)
        try:
            html = fetch_html(q)
        except Exception as e:
            print("  html fail", e, file=sys.stderr)
            fail += 1
            time.sleep(3)
            continue
        urls = extract_urls(html)
        if not urls:
            print("  no urls in html len=", len(html), file=sys.stderr)
            fail += 1
            time.sleep(3)
            continue
        saved = False
        for u in urls:
            if download(u, dest):
                print("  ->", dest, dest.stat().st_size)
                saved = True
                ok += 1
                break
        if not saved:
            fail += 1
        time.sleep(2.5 + (i % 3))
    print("done ok", ok, "fail", fail)


if __name__ == "__main__":
    main()
