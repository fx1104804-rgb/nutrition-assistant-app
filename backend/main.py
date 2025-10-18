from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
import requests
import threading
import webbrowser
import sys

# ======== 智谱AI配置 ========
API_KEY = "c314caf89b3640bbb595484861a583ac.Bc1jfhPpF2xJDEuQ"
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

# ======== 定义FastAPI应用 ========
app = FastAPI()

# 允许跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======== 数据模型 ========
class UserInput(BaseModel):
    age: int
    sex: str
    goal: str

# ======== 调用智谱API ========
def call_chatglm(prompt: str) -> str:
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "glm-4",
        "messages": [
            {"role": "system", "content": "你是一个营养配餐助手，基于中国居民膳食指南生成饮食计划。"},
            {"role": "user", "content": prompt},
        ],
    }
    try:
        response = requests.post(API_URL, headers=headers, json=data)
        result = response.json()
        return result["choices"][0]["message"]["content"]
    except Exception as e:
        return f"调用接口出错：{e}"

# ======== 核心接口 ========
@app.post("/api/plan")
def get_plan(user: UserInput):
    prompt = f"""
    请根据中国居民膳食指南，为 {user.age} 岁 {user.sex} 用户，
    健康目标是 {user.goal}，
    生成一天三餐的营养餐计划，包含：
    - 每餐的菜谱
    - 预计热量（kcal）
    - 蛋白质（g）
    - 一句饮食建议
    """
    result = call_chatglm(prompt)
    return {"result": result}

# ======== 静态文件托管（前端） ========
if getattr(sys, 'frozen', False):
    # 如果是打包后的exe
    base_path = os.path.dirname(sys.executable)
else:
    # 如果是源码运行
    base_path = os.path.dirname(__file__)

frontend_dir = os.path.join(base_path, "../frontend/dist")
if not os.path.exists(frontend_dir):
    frontend_dir = os.path.join(base_path, "frontend/dist")

print("✅ 加载前端路径：", frontend_dir)
app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")

# ======== 自动打开浏览器 ========
def open_browser():
    import time
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8000")

# ======== 启动入口 ========
if __name__ == "__main__":
    import uvicorn
    threading.Thread(target=open_browser).start()
    print("✅ 科学膳食营养配餐智能体已启动！访问 http://127.0.0.1:8000")
    
    uvicorn.run(app, host="127.0.0.1", port=8000)
