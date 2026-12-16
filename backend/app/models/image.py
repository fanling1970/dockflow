from datetime import datetime
from app.models.db import db

class Image(db.Model):
    __tablename__ = 'images'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    tag = db.Column(db.String(100), nullable=False)
    size = db.Column(db.Integer)  # 大小（字节）
    size_human = db.Column(db.String(50))  # 人类可读的大小
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    architecture = db.Column(db.String(50))
    os = db.Column(db.String(100))
    
    def __repr__(self):
        return f'<Image {self.name}:{self.tag}>'
