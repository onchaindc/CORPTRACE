#!/usr/bin/env python3
"""Patch the three registered legacy YAMLs (fx, cve, stock):
- docs.repository -> the CORPTRACE repo (the registration home);
- inject input_schema derived from the declared params (same shape as the
  generated miners, so the node's request builder sees our fields).
Content otherwise untouched — these are already on-chain.
"""
from pathlib import Path

import yaml

REPO = "https://github.com/onchaindc/CORPTRACE/tree/main/miners/{slug}"

SLUGS = ["nightshift-fx", "nightshift-cve", "nightshift-stock"]

for slug in SLUGS:
    path = Path(f"miners/{slug}/miner.yaml")
    doc = yaml.safe_load(path.read_text())
    doc["docs"]["repository"] = REPO.format(slug=slug)

    props: dict = {}
    required: list[str] = []
    for ep in doc.get("endpoints", []):
        params = (ep.get("params") or {}).get("query") or {}
        for slot in ("required", "optional"):
            for p in params.get(slot) or []:
                props[p["name"]] = {"type": p["type"], "description": str(p.get("description") or "").strip()}
                if slot == "required" and p["name"] not in required:
                    required.append(p["name"])
    doc["input_schema"] = {"type": "object", "required": required or ["query"], "properties": props}

    with path.open("w", encoding="utf-8") as f:
        yaml.dump(doc, f, sort_keys=False, allow_unicode=True, width=100, default_flow_style=False)
    print("patched", path)
