from datetime import datetime
from app.models.db import db

class Container(db.Model):
    __tablename__ = 'containers'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    image = db.Column(db.String(500), nullable=False)
    status = db.Column(db.String(50), default='created')  # created, running, paused, restarted, removing, exited, dead
    ports = db.Column(db.Text, default='[]')  # JSON 格式的端口映射
    labels = db.Column(db.Text, default='{}')  # JSON 格式的标签
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    cpu_usage = db.Column(db.Float)
    memory_usage = db.Column(db.Float)
    memory_limit = db.Column(db.Float)
    
    def __repr__(self):
        return f'<Container {self.name}>'
