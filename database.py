from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

# データベース保存場所（SQLiteの場合）
SQLALCHEMY_DATABASE_URL = "sqlite:///./todo.db"

# データベース保存場所（MySQLの場合）
# SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:root@localhost/SampleDB"

# データベースエンジンの作成（SQLiteの場合）
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# データベースエンジンの作成（MySQLの場合）
# engine = create_engine(SQLALCHEMY_DATABASE_URL)

# セッションの作成
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ベースクラスの作成
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()