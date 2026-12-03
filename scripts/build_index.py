#!/usr/bin/env python3
"""Build site/index.json from recordings/meta/*.json (run by the GitHub Action, not by n8n)."""
import glob
import json
import os
import sys

meta_dir = sys.argv[1] if len(sys.argv) > 1 else "recordings/meta"
out = sys.argv[2] if len(sys.argv) > 2 else "site/index.json"

calls = []
for p in glob.glob(os.path.join(meta_dir, "*.json")):
    try:
        with open(p, encoding="utf-8") as f:
            m = json.load(f)
    except Exception as e:
        print(f"skip {p}: {e}")
        continue
    if m.get("callId") and m.get("audio"):
        calls.append(m)

calls.sort(key=lambda m: m.get("startedAt") or "", reverse=True)
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump({"count": len(calls), "calls": calls}, f, ensure_ascii=False)
print(f"{len(calls)} calls -> {out}")
