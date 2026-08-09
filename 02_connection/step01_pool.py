
from __future__ import annotations

import sys
from pathlib import Path

# 允许直接运行本文件时导入 src.*
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.db import pool, query


def main() -> None:
    db = query("SELECT current_database() AS name")
    print("当前数据库:", db["rows"][0]["name"])

    ext = query(
        "SELECT extname, extversion FROM pg_extension WHERE extname = %s",
        ("vector",),
    )
    if ext["rows"]:
        row = ext["rows"][0]
        print(f"pgvector: {row['extname']} {row['extversion']}")
    else:
        print("未找到 vector 扩展，请先完成 01 小节并 docker compose up")

    tables = query(
        """
        SELECT tablename
        FROM pg_tables
        WHERE schemaname = 'public'
        ORDER BY tablename
        """
    )
    print("public 表:", [r["tablename"] for r in tables["rows"]])


if __name__ == "__main__":
    try:
        main()
    finally:
        pool.close()