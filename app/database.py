from sqlalchemy import create_engine,BigInteger,Integer
from sqlalchemy.orm import sessionmaker,DeclarativeBase,Mapped,mapped_column
from datetime import datetime
from sqlalchemy.sql import func
from .core.config import settings
from .utils import pascal_to_snake,get_timestamp


engine = create_engine(settings.DATABASE_URL,**settings.SQLALCHEMY_DATABASE_SETTINGS)
SessionLocal = sessionmaker(autocommit=settings.SQLALCHEMY_SESSION_SETTINGS['autocommit'], autoflush=settings.SQLALCHEMY_SESSION_SETTINGS['autoflush'], bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- 自定义基类 ----------
class Base(DeclarativeBase):
    __abstract__ = True

    # 自动生成表名
    @classmethod
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if not hasattr(cls, "__tablename__"):
            # 将类的大驼峰命名改为下划线命名
            cls.__tablename__ = pascal_to_snake(cls.__name__)

    # 公共字段
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    created_at: Mapped[int] = mapped_column(BigInteger,default=get_timestamp)
    updated_at: Mapped[int] = mapped_column(BigInteger,onupdate=get_timestamp,nullable=True)
    latest_at: Mapped[int] = mapped_column(BigInteger,default=get_timestamp,onupdate=get_timestamp)
