
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import conversations, messages, users
from src.db import pool, query


def main() -> None:
    user = users.create_user("embedding 演示用户")
    conversation = conversations.create_conversation(
        user["id"],
        "embedding 演示",
    )

    content = "可以使用 pgvector 做向量相似度搜索。"
    vector = messages.get_embeddings().embed_query(content)
    print(f"embedding 维度: {len(vector)}")

    row = messages.create_message(
        conversation["id"],
        "assistant",
        content,
        with_embedding=True,
    )
    print("写入消息:", row)

    stored = query(
        """
        SELECT id, embedding IS NOT NULL AS has_embedding
        FROM messages WHERE id = %s
        """,
        (row["id"],),
    )
    print("库中是否有向量:", stored["rows"][0])

    users.delete_user(user["id"])
    print("已清理演示数据")


if __name__ == "__main__":
    try:
        main()
    finally:
        pool.close()
