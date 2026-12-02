"""Check slide screenshots: all inside closed <details class="shot">, each with 2-4 <li>, paths exist, no duplicate per page."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent
ok = True
pages = sys.argv[1:] or [p.name for p in (root/"parts").glob("*.html")]
for name in pages:
    s = (root/"parts"/name).read_text()
    if re.search(r'<details[^>]*\sopen', s): print(name, "has <details open>"); ok = False
    imgs = re.findall(r'<img[^>]*src="([^"]+)"', s)
    dup = {x for x in imgs if imgs.count(x) > 1}
    if dup: print(name, "duplicate:", sorted(dup)); ok = False
    for x in imgs:
        if not (root.parent/x).exists() and not (root/"out"/x).exists():
            print(name, "missing file:", x); ok = False
    blocks = re.findall(r'<details class="shot">(.*?)</details>', s, re.S)
    inblk = sum(len(re.findall(r'<img', b)) for b in blocks)
    if inblk != len(imgs): print(name, f"{len(imgs)-inblk} <img> not inside details.shot"); ok = False
    for b in blocks:
        n = len(re.findall(r'<li', b)); m = re.search(r'src="([^"]+)"', b)
        if not (2 <= n <= 4): print(name, "explanation points =", n, "for", m.group(1) if m else "?"); ok = False
    print(f"{name}: {len(imgs)} screenshots")
print("ALL OK" if ok else "PROBLEMS FOUND")
