import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///dockflow.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JSON_SORT_KEYS = False
    
    # Docker 配置
    DOCKER_HOST = os.getenv('DOCKER_HOST', 'unix:///var/run/docker.sock')
    
    # SSH 配置（连接宿主机）
    SSH_HOST = os.getenv('SSH_HOST', '192.168.100.1')
    SSH_PORT = int(os.getenv('SSH_PORT', '22'))
    SSH_USER = os.getenv('SSH_USER', 'root')
    SSH_PASSWORD = os.getenv('SSH_PASSWORD', '')
    SSH_KEY_PATH = os.getenv('SSH_KEY_PATH', '')
