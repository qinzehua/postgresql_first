
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import users
from src.db import pool


def main() -> None:
    print("=== 用户 CRUD ===")

    user = users.create_user("张三")
    print("创建用户:", user)

    fetched = users.get_user_by_id(user["id"])
    print("查询用户:", fetched)

    updated = users.update_user(user["id"], "李四")
    print("更新用户:", updated)

    deleted = users.delete_user(user["id"])
    print("删除用户:", deleted)


if __name__ == "__main__":
    try:
        main()
    finally:
        pool.close()
