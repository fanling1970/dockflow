from datetime import datetime
from app.models.db import db

class Volume(db.Model):
    __tablename__ = 'volumes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    driver = db.Column(db.String(100), default='local')
    scope = db.Column(db.String(50), default='local')
    mountpoint = db.Column(db.String(500))  # 挂载点路径
    labels = db.Column(db.Text, default='{}')  # JSON 格式的标签
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Volume {self.name}>'
