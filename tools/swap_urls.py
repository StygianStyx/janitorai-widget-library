#!/usr/bin/env python3
"""Swap {{EXAMPLE_NN_URL}} tokens for live Janitor Media Library URLs across every .html and .md file.

1. Upload assets/example-01..15 to the JanitorAI Media Library (images must come from there).
2. Paste each approved URL into tools/image_urls.json, e.g.
     "EXAMPLE_01_URL": "https://ella.janitorai.com/media-approved/xxxx.webp"
3. Run:  python3 tools/swap_urls.py            (or --dry-run to only report)
Empty entries are skipped, so you can fill the map a few at a time. Re-running is safe.
Use --reverse to turn live URLs back into tokens.
"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def main():
    dry = "--dry-run" in sys.argv; rev = "--reverse" in sys.argv
    mp = json.loads((ROOT / "tools" / "image_urls.json").read_text())
    pairs = [("{{%s}}" % k, v) for k, v in mp.items() if v and not k.startswith("_")]
    if rev: pairs = [(v, k) for k, v in pairs]
    changed = 0
    for p in sorted(list(ROOT.rglob("*.html")) + list(ROOT.rglob("*.md"))):
        if ".git" in p.parts or "tools" in p.parts: continue
        s = p.read_text(encoding="utf-8"); o = s
        for a, b in pairs: s = s.replace(a, b)
        if s != o:
            changed += 1; print("updated", p.relative_to(ROOT))
            if not dry: p.write_text(s, encoding="utf-8")
    print(f"{len(pairs)} mappings, {changed} files {'would change' if dry else 'changed'}")
if __name__ == "__main__":
    main()
