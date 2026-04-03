# app/api/v1/signup.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.schemas import (
    ResponseBase, SignupProjectResponse, 
    AddSignupProjectRequest, DeleteSignupProjectRequest
)
from app.crud.crud import (
    get_signup_projects_by_openid, create_signup_project,
    delete_signup_project_by_name, check_project_exists
)

router = APIRouter()


@router.get("/list")
async def list_signup_projects(openid: str, db: Session = Depends(get_db)):
    """
    获取用户的签到项目列表
    """
    if not openid:
        raise HTTPException(status_code=400, detail="openid不能为空")
    
    projects = get_signup_projects_by_openid(db, openid)
    project_list = [SignupProjectResponse.from_orm_model(p) for p in projects]
    
    return ResponseBase(code=0, msg="获取成功", data=project_list)


@router.post("/add")
async def add_signup_projects(openid: str, request: AddSignupProjectRequest, db: Session = Depends(get_db)):
    """
    添加签到项目
    """
    if not openid:
        raise HTTPException(status_code=400, detail="openid不能为空")
    
    if not request.projects:
        return ResponseBase(code=1, msg="项目列表不能为空")
    
    added_projects = []
    for name in request.projects:
        name = name.strip()
        if not name:
            continue
        
        # 检查是否已存在
        if check_project_exists(db, openid, name):
            continue
        
        project = create_signup_project(db, openid, name, request.subscribe_authorized)
        added_projects.append(SignupProjectResponse.from_orm_model(project))
    
    return ResponseBase(
        code=0, 
        msg=f"成功添加{len(added_projects)}个项目", 
        data=added_projects
    )


@router.post("/delete")
async def delete_signup_project(openid: str, request: DeleteSignupProjectRequest, db: Session = Depends(get_db)):
    """
    删除签到项目
    """
    if not openid:
        raise HTTPException(status_code=400, detail="openid不能为空")
    
    success = delete_signup_project_by_name(db, openid, request.name)
    
    if success:
        return ResponseBase(code=0, msg="删除成功")
    else:
        return ResponseBase(code=1, msg="删除失败，项目不存在")
