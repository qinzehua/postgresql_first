from src.db import query


def create_user(name: str):
    result = query(
        "INSERT INTO users (name) VALUES (%s) RETURNING *",
        (name,),
    )
    return result["rows"][0]


def get_user_by_id(user_id: int):
    result = query("SELECT * FROM users WHERE id = %s", (user_id,))
    return result["rows"][0] if result["rows"] else None


def get_all_users():
    result = query("SELECT * FROM users ORDER BY id")
    return result["rows"]


def update_user(user_id: int, name: str):
    result = query(
        "UPDATE users SET name = %s WHERE id = %s RETURNING *",
        (name, user_id),
    )
    return result["rows"][0] if result["rows"] else None


def delete_user(user_id: int) -> bool:
    result = query("DELETE FROM users WHERE id = %s", (user_id,))
    return result["rowcount"] > 0