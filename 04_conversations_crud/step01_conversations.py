
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import conversations, users
from src.db import pool


def main() -> None:
    print("=== 会话 CRUD ===")

    user = users.create_user("会话演示用户")
    print("创建用户:", user)

    conversation = conversations.create_conversation(user["id"], "第一次对话")
    print("创建会话:", conversation)

    listing = conversations.get_conversations_by_user_id(user["id"])
    print("用户的会话列表:", listing)

    updated = conversations.update_conversation(
        conversation["id"],
        title="更新后的标题",
    )
    print("更新会话:", updated)

    # 清理演示数据（级联会删会话）
    users.delete_user(user["id"])
    print("已清理演示用户（级联删除会话）")


if __name__ == "__main__":
    try:
        main()
    finally:
        pool.close()
