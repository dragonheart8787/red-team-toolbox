#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LDAP 只讀盤點器 - 教育用
使用 ldap3 讀取使用者、群組、電腦、OU，輸出 JSON/CSV。
不做任何寫入或修改，僅供 AD 環境學習與稽核。
"""
import json
import csv
from pathlib import Path
from typing import Optional, List, Dict, Any
from datetime import datetime

try:
    from ldap3 import Server, Connection, ALL, SUBTREE
    HAS_LDAP3 = True
except ImportError:
    HAS_LDAP3 = False


def inventory_users(
    server: str,
    base_dn: str,
    user: Optional[str] = None,
    password: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """只讀查詢使用者（需匿名或唯讀帳號）"""
    if not HAS_LDAP3:
        return [{"error": "請安裝 ldap3: pip install ldap3"}]
    try:
        s = Server(server, get_info=ALL)
        conn = Connection(s, user=user, password=password, auto_bind=True)
        conn.search(
            base_dn,
            "(objectClass=user)",
            attributes=["sAMAccountName", "displayName", "mail", "memberOf"],
            search_scope=SUBTREE,
        )
        users = []
        for e in conn.entries:
            users.append({
                "sam": str(e.sAMAccountName) if e.sAMAccountName else "",
                "displayName": str(e.displayName) if e.displayName else "",
                "mail": str(e.mail) if e.mail else "",
                "memberOf": [str(m) for m in (e.memberOf or [])],
            })
        conn.unbind()
        return users
    except Exception as ex:
        return [{"error": str(ex)}]


def inventory_groups(base_dn: str, conn) -> List[Dict[str, Any]]:
    """只讀查詢群組"""
    conn.search(
        base_dn,
        "(objectClass=group)",
        attributes=["sAMAccountName", "displayName", "member"],
        search_scope=SUBTREE,
    )
    return [
        {
            "name": str(e.sAMAccountName) if e.sAMAccountName else "",
            "displayName": str(e.displayName) if e.displayName else "",
            "members": [str(m) for m in (e.member or [])],
        }
        for e in conn.entries
    ]


def run_inventory(
    server: str,
    base_dn: str,
    user: Optional[str] = None,
    password: Optional[str] = None,
    output_dir: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    執行 LDAP 只讀盤點，輸出 JSON 與 CSV。
    返回摘要與輸出路徑。
    """
    out = output_dir or Path(".")
    out.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    result = {
        "timestamp": datetime.now().isoformat(),
        "server": server,
        "base_dn": base_dn,
        "mode": "read_only",
        "users": [],
        "groups": [],
        "output_files": [],
    }
    if not HAS_LDAP3:
        result["error"] = "請安裝 ldap3: pip install ldap3"
        return result
    try:
        users = inventory_users(server, base_dn, user, password)
        result["users"] = users
        if users and "error" not in users[0]:
            json_path = out / f"ldap_users_{ts}.json"
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(users, f, indent=2, ensure_ascii=False)
            result["output_files"].append(str(json_path))
            csv_path = out / f"ldap_users_{ts}.csv"
            if users:
                with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=["sam", "displayName", "mail"])
                    w.writeheader()
                    for u in users:
                        if "error" not in u:
                            w.writerow({k: u.get(k, "") for k in ["sam", "displayName", "mail"]})
            result["output_files"].append(str(csv_path))
    except Exception as e:
        result["error"] = str(e)
    return result
