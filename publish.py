"""Puts the films of all jobs together in site/ with one index.json. A film that was not made this time stays, if it is at most four days old."""
import datetime as dt, json, urllib.parse, urllib.request
from pathlib import Path

site, BASE = Path("site"), "https://freegrasss.github.io/asif-past/"; site.mkdir(exist_ok=True); items = []; now = dt.datetime.now(dt.timezone.utc)
for part in sorted(site.glob("part-*.json")): items += json.loads(part.read_text()); part.unlink()
if not items: raise SystemExit("no films were made: the site stays as it is")
get = lambda u: urllib.request.urlopen(BASE + urllib.parse.quote(u), timeout=300).read()
try:
    have = {i["order"] for i in items}
    for i in json.loads(get("index.json"))["items"]:
        if i["order"] in have or now - dt.datetime.fromisoformat(i["updated"]).replace(tzinfo=dt.timezone.utc) > dt.timedelta(days=4): continue
        for k in ("file", "video", "still"):
            if i[k]: (site / i[k]).write_bytes(get(i[k]))
        items.append(i); print("kept from last time:", i["name"])
except Exception as e: print(f"nothing kept from last time: {e!r}")
items.sort(key=lambda i: i["order"]); (site / "index.json").write_text(json.dumps({"updated": f"{now:%Y-%m-%d %H:%M} UTC", "items": items}, indent=1))
(site / "index.html").write_text("<!DOCTYPE html><meta charset='utf-8'><title>The weather of the last thirty days</title><p>Films of <a href='https://freegrasss.github.io/asif-charts-demo/weather.html'>ASIF Charts</a>.</p>")
print(len(items), "films,", round(sum(f.stat().st_size for f in site.rglob("*") if f.is_file()) / 1e6), "MB (GitHub allows 1000)")
