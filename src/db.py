import os

from dotenv import load_dotenv
from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

load_dotenv()

pool = ConnectionPool(
    conninfo=os.environ["DATABASE_URL"],
    kwargs={"row_factory": dict_row},
    open=True,
)


def query(text: str, params=None):
    """执行 SQL，返回与 JS `pg` 相近的结果结构：rows / rowcount。"""
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(text, params)
            if cur.description is not None:
                rows = cur.fetchall()
                return {"rows": rows, "rowcount": cur.rowcount}
            return {"rows": [], "rowcount": cur.rowcount}
