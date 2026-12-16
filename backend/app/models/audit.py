from datetime import datetime
from app.models.db import db

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    action = db.Column(db.String(100), nullable=False)  # create, update, delete, start, stop, restart, etc.
    resource_type = db.Column(db.String(50), nullable=False)  # container, image, compose, etc.
    resource_id = db.Column(db.String(255), nullable=False)
    user_id = db.Column(db.Integer, nullable=True)
    user_name = db.Column(db.String(100), nullable=True)
    ip_address = db.Column(db.String(50), nullable=True)
    details = db.Column(db.Text)  # JSON 格式的详细信息
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<AuditLog {self.action} on {self.resource_type}.{self.resource_id}>'
