"""Once, and whenever the cache of this workflow is lost: brings back the maps that are already on a website, so they don't have to be made again.
First from this repository's own website, then from the place where they stood until 1 January 2027 (asif-globe)."""
import json, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
B = Path("site/past")
if (B / "centres.json").exists(): sys.exit(print("the maps are in the cache:", len(list(B.glob("2*.webp")))))
def web(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "ASIF Charts"}), timeout=60).read()
        except Exception as e: err = e
    raise err
for base in ("https://freegrasss.github.io/asif-past/past/", "https://freegrasss.github.io/asif-globe/past/"):
    try:
        book, c, made = json.loads(web(base + "weather.json")), web(base + "centres.json"), web(base + "made.txt"); L = book["layers"]; B.mkdir(parents=True, exist_ok=True)
        sets = ["", "p", "j", "r", "v"] + [f for k, f in (("t700", "d"), ("t850", "k"), ("z500", "m"), ("w70", "n"), ("w10", "q")) if k in L]
        names = [n + k for _, n in book["frames"] for k in sets] + [n + "i" for n in book["ice"]]; lost = []
        def bring(n):
            try: (B / f"{n}.webp").write_bytes(web(f"{base}{n}.webp"))
            except Exception as e: lost.append((n, repr(e)[:60]))
        with ThreadPoolExecutor(12) as pool: list(pool.map(bring, names))
        print("brought", len(names) - len(lost), "of", len(names), "from", base, lost[:5])
        if len(lost) > len(names) * .2: continue
        (B / "centres.json").write_bytes(c); (B / "made.txt").write_bytes(made); break      # a map that is missing is made again by globe.py
    except Exception as e: print("not at", base, repr(e)[:120])
