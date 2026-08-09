# PostgreSQL + pgvector 教程

使用 Python（psycopg3 + sentence-transformers）操作 PostgreSQL 数据库，实现用户、会话、消息的 CRUD，以及基于 pgvector 的语义检索。

## 环境准备

```bash
# 1. 启动 PostgreSQL + pgAdmin（需要 2～4 GB 空闲内存）
docker compose up -d

# 2. 安装依赖
uv sync
```

## 练习顺序

按序号从小到大依次阅读和运行，每个模块都依赖前一个模块的知识：

| 序号 | 目录 | 内容 | 核心知识点 |
| ---- | ---- | ---- | ---------- |
| 1 | [02_connection/](02_connection/) | 数据库连接池 | `ConnectionPool`、`dict_row`、环境变量 |
| 2 | [03_users_crud/](03_users_crud/) | 用户 CRUD | `INSERT` / `SELECT` / `UPDATE` / `DELETE`、`RETURNING` |
| 3 | [04_conversations_crud/](04_conversations_crud/) | 会话 CRUD | 外键关联、`JOIN` 查询 |
| 4 | [05_messages_crud/](05_messages_crud/) | 消息 CRUD | `CHECK` 约束、条件查询 |
| 5 | [06_vector_search/](06_vector_search/) | 向量语义检索 | embedding 生成、`pgvector`、`hnsw` 索引、余弦相似度搜索 |

完成后可运行 [src/main.py](src/main.py) 查看完整的 CRUD + 语义检索演示流程。

## 数据库表结构

```
users ──< conversations ──< messages (含 embedding 向量)
```

- **users** — 用户表
- **conversations** — 会话表，通过 `user_id` 外键关联用户
- **messages** — 消息表，通过 `conversation_id` 外键关联会话，`embedding` 列存储向量用于语义搜索
