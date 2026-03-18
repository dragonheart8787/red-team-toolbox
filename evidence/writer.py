#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
證據寫入器：提供 save_bytes 與 index.json 管理
用法：python evidence/writer.py --out artifacts --name ffuf_top.json --from file --path artifacts/ffuf.json --meta '{"tool":"ffuf"}'
"""

import os
import json
import time
import hashlib
import argparse
from pathlib import Path


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def ensure_dir(p: Path) -> Path:
    p.mkdir(parents=True, exist_ok=True)
    return p


def load_bytes_from(path: Path) -> bytes:
    return Path(path).read_bytes()


def save_bytes(outdir: Path, name: str, data: bytes, meta: dict) -> dict:
    ensure_dir(outdir)
    ts = int(time.time())
    fname = f"{ts}_{name}"
    fpath = outdir / fname
    fpath.write_bytes(data)
    digest = sha256_bytes(data)

    index = outdir / "index.json"
    items = []
    if index.exists():
        try:
            items = json.loads(index.read_text(encoding="utf-8"))
        except Exception:
            items = []
    record = {
        "file": str(fpath),
        "sha256": digest,
        "ts": ts,
        "meta": meta or {}
    }
    items.append(record)
    index.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    return record


def main():
    ap = argparse.ArgumentParser(description="證據寫入器")
    ap.add_argument("--out", required=True, help="輸出目錄")
    ap.add_argument("--name", required=True, help="檔名（不含時間戳）")
    ap.add_argument("--from", dest="from_kind", choices=["file","stdin"], default="file")
    ap.add_argument("--path", help="來源檔案路徑（from=file 時必填）")
    ap.add_argument("--meta", default="{}", help="JSON 字串，附加中繼資料")
    args = ap.parse_args()

    outdir = Path(args.out)
    if args.from_kind == "file":
        if not args.path:
            raise SystemExit("--path 必填")
        data = load_bytes_from(Path(args.path))
    else:
        data = os.read(0, 10_000_000)  # 讀取 stdin 最多 10MB

    try:
        meta = json.loads(args.meta)
    except Exception:
        meta = {"raw": args.meta}

    rec = save_bytes(outdir, args.name, data, meta)
    print(json.dumps(rec, ensure_ascii=False))


if __name__ == "__main__":
    main()


