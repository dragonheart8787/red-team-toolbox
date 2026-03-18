#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
簡易 JSON Schema 驗證器
用法：python validators/json_validate.py --schema schemas/findings.schema.json --data artifacts/sample.json
"""

import json
import argparse
from pathlib import Path


def load_json(p: Path):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def validate(schema: dict, data: dict) -> list:
    """極簡驗證：只檢查頂層 required 與型別輪廓（不引入外部依賴）。"""
    errors = []
    if not isinstance(data, dict):
        return ["data is not an object"]
    req = schema.get("required", [])
    for k in req:
        if k not in data:
            errors.append(f"missing required: {k}")
    return errors


def main():
    ap = argparse.ArgumentParser(description="簡易 JSON Schema 驗證器")
    ap.add_argument("--schema", required=True)
    ap.add_argument("--data", required=True)
    args = ap.parse_args()

    schema = load_json(Path(args.schema))
    data = load_json(Path(args.data))
    errors = validate(schema, data)
    if errors:
        print("❌ 驗證失敗:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)
    print("✅ 驗證通過")


if __name__ == "__main__":
    main()


