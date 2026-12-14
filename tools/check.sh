#!/bin/sh
# The project's check: the capture tool parses, and the media manifest matches the files on disk.
set -e
cd "$(dirname "$0")/.."
sh -n tools/capture/capture.sh
python3 -I -m py_compile tools/capture/encode.py
rm -rf tools/capture/__pycache__
python3 -I - <<'PY'
import json, os, sys
cat = json.load(open("tools/capture/catalog.json"))
bad = [k for k, v in cat.items() if not {"category", "title", "caption"} <= set(v)]
assert not bad, f"catalog entries missing fields: {bad}"
p = "site/media/manifest.json"
if os.path.exists(p):
    m = json.load(open(p))
    assert m["count"] == len(m["items"]), "manifest count is wrong"
    for i in m["items"]:
        for k in ("file", "thumb"):
            assert os.path.exists(os.path.join("site/media", i[k])), f"missing {i[k]}"
        assert i["id"] in cat, f"{i['id']} is not in the catalog"
    print(f"manifest ok: {m['count']} items")
print("check ok")
PY
