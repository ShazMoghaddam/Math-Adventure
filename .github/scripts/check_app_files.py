"""Check that every file the PWA depends on exists.

Fails if manifest.json lists an icon that isn't in the repo, or if sw.js
caches a local file that doesn't exist. Either one stops the app installing
or working offline.
"""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
problems = []

manifest = json.loads((root / "manifest.json").read_text())
for key in ("name", "short_name", "start_url", "icons"):
    if key not in manifest:
        problems.append(f"manifest.json is missing '{key}'")
for icon in manifest.get("icons", []):
    if not (root / icon["src"]).is_file():
        problems.append(f"manifest.json lists {icon['src']}, which doesn't exist")

sw = (root / "sw.js").read_text()
for path in re.findall(r"['\"](\.?/[^'\"]*)['\"]", sw):
    local = path.lstrip("./").lstrip("/")
    if local and not path.startswith("http") and not (root / local).is_file():
        problems.append(f"sw.js caches {path}, which doesn't exist")
    if path.startswith("/") and path != "/":
        problems.append(f"sw.js uses {path}; use ./ paths so it works under the GitHub Pages folder")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print(f"OK: {len(manifest.get('icons', []))} icons and service worker files all present")
