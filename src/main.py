
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import conversations, messages, users
from src.db import pool


def run() -> None:
    print("=== 用户 CRUD ===")

    user = users.create_user("张三")
    print("创建用户:", user)

    fetched_user = users.get_user_by_id(user["id"])
    print("查询用户:", fetched_user)

    updated_user = users.update_user(user["id"], "李四")
    print("更新用户:", updated_user)

    print("\n=== 会话 CRUD ===")

    conversation = conversations.create_conversation(user["id"], "第一次对话")
    print("创建会话:", conversation)

    user_conversations = conversations.get_conversations_by_user_id(user["id"])
    print("用户的会话列表:", user_conversations)

    updated_conversation = conversations.update_conversation(
        conversation["id"],
        title="更新后的标题",
    )
    print("更新会话:", updated_conversation)

    print("\n=== 消息 CRUD ===")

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

    conversation_messages = messages.get_messages_by_conversation_id(
        conversation["id"]
    )
    print("会话消息列表:", conversation_messages)

    updated_message = messages.update_message(
        user_message["id"],
        "你好，请介绍一下 pgvector",
    )
    print("更新消息:", updated_message)

    print("\n=== 语义检索 ===")

    seed_messages = [
        {"role": "user", "content": "PostgreSQL 支持哪些数据类型？"},
        {
            "role": "assistant",
            "content": (
                "PostgreSQL 支持整数、文本、JSON、数组，"
                "以及 pgvector 扩展提供的向量类型。"
            ),
        },
        {"role": "user", "content": "怎么做相似度搜索？"},
        {
            "role": "assistant",
            "content": (
                "可以使用 pgvector 的 cosine 距离运算符 <=>，"
                "配合 hnsw 索引加速向量检索。"
            ),
        },
    ]

    for msg in seed_messages:
        messages.create_message(
            conversation["id"],
            msg["role"],
            msg["content"],
            True,
        )
    print(f"已写入 {len(seed_messages)} 条带 embedding 的消息")

    search_queries = ["向量相似度怎么查", "关系型数据库有哪些类型"]

    for search_text in search_queries:
        print(f'\n搜索: "{search_text}"')
        results = messages.search_similar_messages(
            conversation["id"],
            search_text,
            3,
        )
        if not results:
            print("  无匹配结果")
            continue
        for i, row in enumerate(results):
            similarity = float(row["similarity"])
            print(
                f"  {i + 1}. [{row['role']}] {row['content']} "
                f"(similarity: {similarity:.4f})"
            )

    # print("\n=== 清理 ===")
    # messages.delete_message(assistant_message["id"])
    # messages.delete_message(updated_message["id"])
    # conversations.delete_conversation(conversation["id"])
    # users.delete_user(user["id"])
    # print("演示数据已清理")


def main() -> None:
    try:
        run()
    except Exception as err:
        print(f"运行失败: {err}")
        raise SystemExit(1) from err
    finally:
        pool.close()


if __name__ == "__main__":
    main()
