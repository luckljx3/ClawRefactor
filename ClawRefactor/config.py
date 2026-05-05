import os
from dotenv import load_dotenv

load_dotenv()

CONFIG = {
    "model": "claude-3-5-sonnet-20240620",  # 可改成你常用的模型
    "temperature": 0.3,
    "max_tokens": 8192,
}

print("✅ 配置加载完成")