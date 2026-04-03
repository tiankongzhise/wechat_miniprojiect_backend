# app/crud/crud.py
from sqlalchemy.orm import Session
from app.models.models import User, SignupProject
from typing import List, Optional


# ============ 用户相关 ============
def get_user_by_openid(db: Session, openid: str) -> Optional[User]:
    """通过openid获取用户"""
    return db.query(User).filter(User.openid == openid).first()


def create_user(db: Session, openid: str, session_key: str = None) -> User:
    """创建用户"""
    user = User(openid=openid, session_key=session_key)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_user_session_key(db: Session, openid: str, session_key: str) -> Optional[User]:
    """更新用户session_key"""
    user = get_user_by_openid(db, openid)
    if user:
        user.session_key = session_key
        db.commit()
        db.refresh(user)
    return user


# ============ 签到项目相关 ============
def get_signup_projects_by_openid(db: Session, openid: str) -> List[SignupProject]:
    """获取用户的所有签到项目"""
    return db.query(SignupProject).filter(SignupProject.openid == openid).order_by(SignupProject.created_at.desc()).all()


def create_signup_project(db: Session, openid: str, name: str, subscribe_authorized: bool = False) -> SignupProject:
    """创建签到项目"""
    project = SignupProject(
        openid=openid,
        name=name,
        status="active" if subscribe_authorized else "pending",
        subscribe_authorized=subscribe_authorized
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def delete_signup_project_by_name(db: Session, openid: str, name: str) -> bool:
    """通过项目名称删除签到项目"""
    project = db.query(SignupProject).filter(
        SignupProject.openid == openid,
        SignupProject.name == name
    ).first()
    if project:
        db.delete(project)
        db.commit()
        return True
    return False


def check_project_exists(db: Session, openid: str, name: str) -> bool:
    """检查项目是否存在"""
    return db.query(SignupProject).filter(
        SignupProject.openid == openid,
        SignupProject.name == name
    ).first() is not None
