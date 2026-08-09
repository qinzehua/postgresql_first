import json
import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings

from src.db import query

load_dotenv()

VALID_ROLES = ("user", "assistant", "system")

_embeddings: OpenAIEmbeddings | None = None


def get_embeddings() -> OpenAIEmbeddings:
    global _embeddings
    if _embeddings is None:
        _embeddings = OpenAIEmbeddings(
            model=os.getenv("EMBEDDING_MODEL") or "text-embedding-v3",
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL"),
        )
    return _embeddings


def create_message(
    conversation_id: int,
    role: str,
    content: str,
    with_embedding: bool = False,
):
    if role not in VALID_ROLES:
        raise ValueError(f"role 必须是 {'、'.join(VALID_ROLES)} 之一")

    if with_embedding:
        vector = get_embeddings().embed_query(content)
        result = query(
            """
            INSERT INTO messages (conversation_id, role, content, embedding)
            VALUES (%s, %s, %s, %s::vector)
            RETURNING id, conversation_id, role, content, created_at
            """,
            (conversation_id, role, content, json.dumps(vector)),
        )
        return result["rows"][0]

    result = query(
        """
        INSERT INTO messages (conversation_id, role, content)
        VALUES (%s, %s, %s)
        RETURNING *
        """,
        (conversation_id, role, content),
    )
    return result["rows"][0]


def get_message_by_id(message_id: int):
    result = query(
        """
        SELECT id, conversation_id, role, content, created_at
        FROM messages WHERE id = %s
        """,
        (message_id,),
    )
    return result["rows"][0] if result["rows"] else None


def get_messages_by_conversation_id(conversation_id: int):
    result = query(
        """
        SELECT id, conversation_id, role, content, created_at
        FROM messages
        WHERE conversation_id = %s
        ORDER BY created_at ASC
        """,
        (conversation_id,),
    )
    return result["rows"]


def update_message(message_id: int, content: str, with_embedding: bool = False):
    if with_embedding:
        vector = get_embeddings().embed_query(content)
        result = query(
            """
            UPDATE messages
            SET content = %s, embedding = %s::vector
            WHERE id = %s
            RETURNING id, conversation_id, role, content, created_at
            """,
            (content, json.dumps(vector), message_id),
        )
        return result["rows"][0] if result["rows"] else None

    result = query(
        "UPDATE messages SET content = %s WHERE id = %s RETURNING *",
        (content, message_id),
    )
    return result["rows"][0] if result["rows"] else None


def delete_message(message_id: int) -> bool:
    result = query("DELETE FROM messages WHERE id = %s", (message_id,))
    return result["rowcount"] > 0


def search_similar_messages(
    conversation_id: int,
    search_text: str,
    limit: int = 5,
):
    vector = get_embeddings().embed_query(search_text)
    vector_literal = json.dumps(vector)
    result = query(
        """
        SELECT id, conversation_id, role, content, created_at,
               1 - (embedding <=> %s::vector) AS similarity
        FROM messages
        WHERE conversation_id = %s AND embedding IS NOT NULL
        ORDER BY embedding <=> %s::vector
        LIMIT %s
        """,
        (vector_literal, conversation_id, vector_literal, limit),
    )
    return result["rows"]
