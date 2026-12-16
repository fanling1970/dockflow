from datetime import datetime
from app.models.db import db

class Compose(db.Model):
    __tablename__ = 'composes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    file_path = db.Column(db.String(500), nullable=False)  # 本地文件路径
    content = db.Column(db.Text, nullable=False)  # Compose YAML 内容
    status = db.Column(db.String(50), default='created')
    services = db.Column(db.Text, default='{}')  # JSON 格式的服务信息
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Compose {self.name}>'
