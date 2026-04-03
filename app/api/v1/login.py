# app/api/v1/login.py
import httpx
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.schemas import LoginRequest, LoginResponse, ResponseBase
from app.crud.crud import get_user_by_openid, create_user, update_user_session_key
from app.core.config import settings

router = APIRouter()


@router.post("", response_model=ResponseBase)
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """
    微信登录接口
    通过微信授权code换取openid
    """
    try:
        # 调用微信接口获取openid
        async with httpx.AsyncClient() as client:
            wx_url = "https://api.weixin.qq.com/sns/jscode2session"
            wx_params = {
                "appid": settings.WECHAT_APPID,
                "secret": settings.WECHAT_SECRET,
                "js_code": request.code,
                "grant_type": "authorization_code"
            }
            response = await client.get(wx_url, params=wx_params)
            wx_data = response.json()
        
        if "errcode" in wx_data and wx_data["errcode"] != 0:
            return ResponseBase(code=wx_data["errcode"], msg=wx_data.get("errmsg", "微信接口调用失败"))
        
        openid = wx_data.get("openid")
        session_key = wx_data.get("session_key")
        
        if not openid:
            return ResponseBase(code=1, msg="获取openid失败")
        
        # 查找或创建用户
        user = get_user_by_openid(db, openid)
        if not user:
            user = create_user(db, openid, session_key)
        else:
            # 更新session_key
            update_user_session_key(db, openid, session_key)
        
        return ResponseBase(
            code=0,
            msg="登录成功",
            data={"openid": openid, "sessionKey": session_key}
        )
        
    except Exception as e:
        return ResponseBase(code=500, msg=f"服务器错误: {str(e)}")
