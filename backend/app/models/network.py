from datetime import datetime
from app.models.db import db

class Network(db.Model):
    __tablename__ = 'networks'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False, unique=True)
    driver = db.Column(db.String(100), default='bridge')
    scope = db.Column(db.String(50), default='local')
    internal = db.Column(db.Boolean, default=False)
    enable_ipv6 = db.Column(db.Boolean, default=False)
    ipam_driver = db.Column(db.String(100), default='default')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Network {self.name}>'
