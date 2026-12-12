#!/usr/bin/env python3
"""Validate Janitor CARD html (widgets/, cards/ and nightmare-before-christmas/card-widgets/) for banned CSS, missing pointer-events, and leaked names.

Usage:  python3 tools/validate_card_html.py            (from the repo root)
Exit code 0 = clean. Profile-page templates in profiles/ are NOT scanned (they may use <style>).

Property checks match CSS properties, not substrings: "margin-top:" and "text-transform:" are fine,
but a bare "top:" or "transform:" property is not.
"""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
BANNED = [
    ("position:absolute", r"position\s*:\s*absolute"), ("position:relative", r"position\s*:\s*relative"),
    ("position:fixed", r"position\s*:\s*fixed"), ("position:sticky", r"position\s*:\s*sticky"),
    ("z-index", r"z-index"), ("top:", r"(?<![\w-])top\s*:"), ("left:", r"(?<![\w-])left\s*:"),
    ("right:", r"(?<![\w-])right\s*:"), ("bottom:", r"(?<![\w-])bottom\s*:"), ("inset:", r"(?<![\w-])inset\s*:"),
    ("object-fit", r"object-fit"), ("overflow:visible", r"overflow(-[xy])?\s*:\s*visible"),
    ("transform:", r"(?<![\w-])transform\s*:"), ("clip-path", r"clip-path"), ("<svg", r"<svg"),
    ("conic-gradient", r"conic-gradient"), ("<style", r"<style"), ("class=", r"\bclass\s*="), ("<script", r"<script"),
]
LEAKS = ["Texas"]
# Extra private words to block (one per line) can live in tools/leak_words.local.txt (git-ignored),
# so the list of names you never want leaked is not itself published.
_local = ROOT / "tools" / "leak_words.local.txt"
if _local.exists():
    LEAKS += [w.strip() for w in _local.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
def check(p):
    s = p.read_text(encoding="utf-8"); errs = []
    for lab, rx in BANNED:
        n = len(re.findall(rx, s, re.I))
        if n: errs.append(f"banned {lab} x{n}")
    for w in LEAKS:
        n = len(re.findall(r"\b%s\b" % re.escape(w), s, re.I))
        if n: errs.append(f"leaked name '{w}' x{n}")
    for m in re.finditer(r"<audio\b[^>]*>", s):
        if "pointer-events:auto" not in m.group(0).replace(" ", ""):
            errs.append("audio tag without pointer-events:auto")
    # every <details> body that holds audio/links must have a pointer-events:auto content div
    for m in re.finditer(r"</summary>(.*?)</details>", s, re.S):
        body = m.group(1)
        if ("<audio" in body or "<a " in body) and "pointer-events:auto" not in body:
            errs.append("open panel with audio/link but no pointer-events:auto")
    if s.count("<details") != s.count("</details>"): errs.append("unbalanced <details>")
    if s.count("<div") != s.count("</div>"): errs.append(f"unbalanced <div> ({s.count('<div')} vs {s.count('</div>')})")
    return errs
def main():
    files = sorted(list((ROOT / "widgets").rglob("*.html")) + list((ROOT / "cards").rglob("*.html"))
                   + list((ROOT / "nightmare-before-christmas" / "card-widgets").glob("*.html")))
    total = 0
    for p in files:
        e = check(p); total += len(e)
        print(("OK   " if not e else "FAIL ") + str(p.relative_to(ROOT)) + ("" if not e else "  -> " + "; ".join(e)))
    print(f"\n{len(files)} files scanned, {total} errors")
    sys.exit(1 if total else 0)
if __name__ == "__main__":
    main()
