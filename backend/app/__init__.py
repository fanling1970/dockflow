"""
DockFlow - Docker 管理面板
后端主应用
"""
import os
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from flask import Flask, jsonify
from flask_cors import CORS
from flask_login import LoginManager
from app.config import Config
from app.models.db import db
from app.services.docker_service import DockerService
from app.services.ssh_service import SSHService

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # 启用 CORS
    CORS(app)
    
    # 初始化扩展
    db.init_app(app)
    login_manager = LoginManager()
    login_manager.init_app(app)
    
    # 注册服务
    docker_service = DockerService()
    ssh_service = SSHService()
    
    # 注册路由
    from app.routes.auth import auth_bp
    from app.routes.container import container_bp
    from app.routes.compose import compose_bp
    from app.routes.image import image_bp
    from app.routes.network import network_bp
    from app.routes.volume import volume_bp
    from app.routes.file import file_bp
    from app.routes.task import task_bp
    from app.routes.audit import audit_bp
    from app.routes.ssh import ssh_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(container_bp, url_prefix='/api/container')
    app.register_blueprint(compose_bp, url_prefix='/api/compose')
    app.register_blueprint(image_bp, url_prefix='/api/image')
    app.register_blueprint(network_bp, url_prefix='/api/network')
    app.register_blueprint(volume_bp, url_prefix='/api/volume')
    app.register_blueprint(file_bp, url_prefix='/api/file')
    app.register_blueprint(task_bp, url_prefix='/api/task')
    app.register_blueprint(audit_bp, url_prefix='/api/audit')
    app.register_blueprint(ssh_bp, url_prefix='/api/ssh')
    
    @app.route('/')
    def index():
        return jsonify({'message': 'DockFlow API', 'version': '1.0.0'})
    
    @app.route('/health')
    def health():
        return jsonify({'status': 'healthy'})
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
