#!/usr/bin/env python3
"""Generate or verify the exteraGram catalog index without third-party dependencies."""
import argparse
import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "chat_export_ai.plugin"
INDEX = ROOT / "extera-plugins.json"
FIELDS = ("id", "name", "description", "author", "version", "icon",
          "app_version", "sdk_version", "category", "requirements")


def generate():
    data = PLUGIN.read_bytes()
    meta = {}
    for node in ast.parse(data).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in {"__" + x + "__" for x in FIELDS}:
                meta[target.id[2:-2]] = ast.literal_eval(node.value)
    for field in ("id", "name", "version"):
        if not meta.get(field):
            raise ValueError(f"Missing plugin metadata: {field}")
    if len(data) > 2 * 1024 * 1024:
        raise ValueError("Plugin exceeds catalog size limit")
    entry = dict(meta, file=PLUGIN.name, sha256=hashlib.sha256(data).hexdigest(), size=len(data))
    return json.dumps({
        "schema": 1,
        "name": "Chat Export + AI",
        "description": "Local Telegram chat exports for exteraGram.",
        "homepage": "https://github.com/Delliaf/exteraGram-chat-export-ai",
        "plugins": [entry],
    }, ensure_ascii=False, indent=2) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the checked-in index is stale")
    args = parser.parse_args()
    expected = generate()
    if args.check:
        if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != expected:
            raise SystemExit("Index is stale: run python scripts/build_index.py")
        print("Catalog index verified.")
    else:
        INDEX.write_text(expected, encoding="utf-8")
        print("Catalog index generated.")
