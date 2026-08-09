
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import conversations, messages, users
from src.db import pool


def main() -> None:
    print("=== 消息 CRUD ===")

    user = users.create_user("消息演示用户")
    conversation = conversations.create_conversation(user["id"], "消息演示会话")

    user_message = messages.create_message(
        conversation["id"],
        "user",
        "你好，请介绍一下 PostgreSQL",
    )
    print("创建用户消息:", user_message)

    assistant_message = messages.create_message(
        conversation["id"],
        "assistant",
        "PostgreSQL 是一个功能强大的开源关系型数据库。",
    )
    print("创建 AI 消息:", assistant_message)

    listing = messages.get_messages_by_conversation_id(conversation["id"])
    print("会话消息列表:", listing)

    updated = messages.update_message(
        user_message["id"],
        "你好，请介绍一下 pgvector",
    )
    print("更新消息:", updated)

    users.delete_user(user["id"])
    print("已清理演示数据")


if __name__ == "__main__":
    try:
        main()
    finally:
        pool.close()
