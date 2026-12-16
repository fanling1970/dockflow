FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    libffi-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件（第一层缓存）
COPY backend/requirements.txt .

# 安装 Python 依赖（缓存层）
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY backend/ ./

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV FLASK_APP=app.__init__:create_app
ENV FLASK_ENV=production

# 暴露端口
EXPOSE 5000

# 启动应用
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:create_app()"]
