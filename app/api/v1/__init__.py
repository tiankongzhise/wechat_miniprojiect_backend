# app/api/v1/__init__.py
from fastapi import APIRouter
from app.api.v1 import login, signup

api_router = APIRouter()
api_router.include_router(login.router, prefix="/login", tags=["登录"])
api_router.include_router(signup.router, prefix="/signup-projects", tags=["签到项目"])
