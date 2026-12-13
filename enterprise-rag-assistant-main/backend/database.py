import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# 获取 backend 文件夹路径
BASE_DIR = Path(__file__).resolve().parent

# 读取 backend/.env
load_dotenv(BASE_DIR / ".env")

# 获取数据库连接地址
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not configured in backend/.env")

# 创建数据库连接引擎
engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def test_database_connection():
    """检查 PostgreSQL 和 pgvector 是否正常。"""
    with engine.connect() as connection:
        database_name = connection.execute(
            text("SELECT current_database()")
        ).scalar_one()

        vector_version = connection.execute(
            text(
                "SELECT extversion FROM pg_extension "
                "WHERE extname = 'vector'"
            )
        ).scalar_one_or_none()

        print(f"Connected to database: {database_name}")
        print(f"pgvector version: {vector_version}")


if __name__ == "__main__":
    test_database_connection()