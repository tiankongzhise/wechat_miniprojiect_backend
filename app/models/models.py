# app/models/models.py
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text
from sqlalchemy.sql import func
from app.database import Base


class User(Base):
    """用户表"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    openid = Column(String(64), unique=True, index=True, nullable=False, comment="微信openid")
    session_key = Column(String(128), nullable=True, comment="会话密钥")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), comment="更新时间")


class SignupProject(Base):
    """签到项目表"""
    __tablename__ = "signup_projects"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    openid = Column(String(64), index=True, nullable=False, comment="用户openid")
    name = Column(String(100), nullable=False, comment="项目名称")
    status = Column(String(20), default="active", comment="状态: active-已开启, pending-待授权, paused-已暂停")
    subscribe_authorized = Column(Boolean, default=False, comment="是否授权订阅消息")
    created_at = Column(DateTime, server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), comment="更新时间")
