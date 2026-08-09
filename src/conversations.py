from src.db import query


def create_conversation(user_id: int, title: str | None = None):
    result = query(
        "INSERT INTO conversations (user_id, title) VALUES (%s, %s) RETURNING *",
        (user_id, title),
    )
    return result["rows"][0]


def get_conversation_by_id(conversation_id: int):
    result = query(
        "SELECT * FROM conversations WHERE id = %s",
        (conversation_id,),
    )
    return result["rows"][0] if result["rows"] else None


def get_conversations_by_user_id(user_id: int):
    result = query(
        "SELECT * FROM conversations WHERE user_id = %s ORDER BY created_at DESC",
        (user_id,),
    )
    return result["rows"]


def get_all_conversations():
    result = query("SELECT * FROM conversations ORDER BY created_at DESC")
    return result["rows"]


def update_conversation(conversation_id: int, *, title: str):
    result = query(
        "UPDATE conversations SET title = %s WHERE id = %s RETURNING *",
        (title, conversation_id),
    )
    return result["rows"][0] if result["rows"] else None


def delete_conversation(conversation_id: int) -> bool:
    result = query(
        "DELETE FROM conversations WHERE id = %s",
        (conversation_id,),
    )
    return result["rowcount"] > 0