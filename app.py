# app.py
import os
import time
from flask import Flask

# 从环境变量读取目标内存（单位 MB）
TARGET_MB = int(os.getenv("MEMORY_MB", "1700"))

# 启动时立即分配内存
print(f"正在分配 {TARGET_MB} MB 内存...")
_memory_holder = bytearray(TARGET_MB * 1024 * 1024)
print(f"已分配 {len(_memory_holder) / (1024**2):.1f} MB")

# 创建 Flask 应用（SAE 需要 HTTP 服务）
app = Flask(__name__)

@app.route("/health")
def health():
    return {"status": "ok", "allocated_mb": TARGET_MB}

@app.route("/")
def home():
    return {"message": "Memory consumer running", "rss_mb": len(_memory_holder) // (1024*1024)}

if __name__ == "__main__":
    # SAE 默认监听 80 端口
    app.run(host="0.0.0.0", port=80)
