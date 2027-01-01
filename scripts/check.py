"""Fail if the profile has dead links, placeholders, missing images or broken SVGs."""
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / "README.md").read_text(encoding="utf-8")
problems = [f"README.md: {m}" for m in re.findall(r"\[(?:NEEDS|TODO|FUTURE)\b[^\]]*|alekha1234", text)]

for path in set(re.findall(r'(?:src|srcset)="(?!https?:)([^"]+)"', text)):
    if not (ROOT / path).is_file():
        problems.append(f"missing image: {path}")

for svg in (ROOT / "assets").glob("*.svg"):
    try:
        ET.parse(svg)
    except ET.ParseError as e:
        problems.append(f"{svg.name}: {e}")


def dead(url):
    request = urllib.request.Request(url, headers={"User-Agent": "link-check"})
    try:
        urllib.request.urlopen(request, timeout=20).close()
    except urllib.error.HTTPError as e:
        # Other codes (403, 429, LinkedIn's 999) mean the site refuses bots, not that the page is gone.
        return f"{e.code} {url}" if e.code in (404, 410) else None
    except OSError as e:
        return f"{e} {url}"


urls = set(re.findall(r'https://[^\s"<>)]+', text))
with ThreadPoolExecutor(8) as pool:
    problems += filter(None, pool.map(dead, urls))

print("\n".join(problems) or f"ok: {len(urls)} links checked")
sys.exit(bool(problems))
