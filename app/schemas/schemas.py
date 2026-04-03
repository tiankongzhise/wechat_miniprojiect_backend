# app/schemas/schemas.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# ============ 通用响应 ============
class ResponseBase(BaseModel):
    code: int = 0
    msg: str = ""
    data: Optional[dict | list] = None


# ============ 登录相关 ============
class LoginRequest(BaseModel):
    code: str  # 微信授权code


class LoginResponse(BaseModel):
    openid: str
    session_key: Optional[str] = None


# ============ 签到项目相关 ============
class SignupProjectBase(BaseModel):
    name: str
    status: str = "active"
    subscribe_authorized: bool = False


class SignupProjectCreate(SignupProjectBase):
    pass


class SignupProjectResponse(SignupProjectBase):
    id: int
    createTime: str  # 前端需要的字段名

    class Config:
        from_attributes = True
    
    @classmethod
    def from_orm_model(cls, project):
        return cls(
            id=project.id,
            name=project.name,
            status=project.status,
            subscribe_authorized=project.subscribe_authorized,
            createTime=project.created_at.strftime("%Y-%m-%d") if project.created_at else ""
        )


class SignupProjectListResponse(BaseModel):
    code: int = 0
    msg: str = ""
    data: List[SignupProjectResponse] = []


class AddSignupProjectRequest(BaseModel):
    projects: List[str]
    subscribe_authorized: bool = False


class DeleteSignupProjectRequest(BaseModel):
    name: str
