# FastAPI 后端服务

## 环境要求
- Python 3.9+

## 安装依赖
```bash
pip install fastapi uvicorn pymysql sqlalchemy python-jose passlib bcrypt python-multipart
```

## 启动服务
```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 项目结构
```
backend/
├── app/
│   ├── api/              # API 路由
│   │   └── v1/
│   │       ├── login.py      # 登录接口
│   │       └── signup.py      # 签到项目接口
│   ├── core/             # 核心配置
│   │   └── config.py
│   ├── models/           # 数据库模型
│   │   └── models.py
│   ├── schemas/          # Pydantic 模型
│   │   └── schemas.py
│   ├── crud/             # 数据库操作
│   │   └── crud.py
│   ├── database.py       # 数据库连接
│   └── main.py           # 应用入口
├── requirements.txt
└── README.md
```

## API 接口

### 1. 登录接口
- **POST** `/api/login`
- 通过微信 code 换取 openid

### 2. 签到项目接口
- **GET** `/api/v1/signup-projects/list` - 获取项目列表
- **POST** `/api/v1/signup-projects/add` - 添加项目
- **POST** `/api/v1/signup-projects/delete` - 删除项目
