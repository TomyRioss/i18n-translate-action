#!/usr/bin/env python3
import json, os, glob, urllib.request

API_URL = "https://i18n-translate.bubbly-devourer.workers.dev"
SOURCE = os.environ.get("SOURCE_LANG", "en")
TARGETS = os.environ.get("TARGET_LANGS", "es").split(",")
PATTERN = os.environ.get("FILES_PATTERN", "*.json")
WORKSPACE = os.environ.get("GITHUB_WORKSPACE", ".")

files = glob.glob(os.path.join(WORKSPACE, PATTERN))
print(f"Found {len(files)} matching files")

for fp in files:
    with open(fp) as f:
        data = json.load(f)
    for target in TARGETS:
        if target == SOURCE: continue
        req = urllib.request.Request(API_URL,
            data=json.dumps({"sourceLang": SOURCE, "targetLangs": [target], "messages": data}).encode(),
            headers={"Content-Type": "application/json"})
        resp = urllib.request.urlopen(req, timeout=60)
        result = json.loads(resp.read())
        if result.get("results") and target in result["results"]:
            outpath = fp.replace(f"/{SOURCE}.json", f"/{target}.json")
            os.makedirs(os.path.dirname(outpath), exist_ok=True)
            with open(outpath, "w") as f:
                json.dump(result["results"][target], f, indent=2, ensure_ascii=False)
            print(f"  → {outpath}")
print("Done!")
