# app/core/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # 应用配置
    APP_NAME: str = "妙妙小工具"
    DEBUG: bool = True
    
    # 数据库配置
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "your_password"
    DB_NAME: str = "miniprogram"
    
    # 微信配置
    WECHAT_APPID: str = "your_appid"
    WECHAT_SECRET: str = "your_secret"
    
    @property
    def DATABASE_URL(self) -> str:
        return f"mysql+pymysql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    @property
    def SQLALCHEMY_DATABASE_SETTINGS(self)->dict:
        return {
                "pool_pre_ping":True,   # 自动检测连接有效性
                "pool_recycle":3600,    # 避免连接过期
        }
    @property
    def SQLALCHEMY_SESSION_SETTINGS(self)->dict:
        return {
            'autocommit':False,
            'autoflush':False
        }

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()


settings = get_settings()
