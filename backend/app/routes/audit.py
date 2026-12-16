from flask import Blueprint, request, jsonify
from flask_login import login_required
from app.models.audit_log import AuditLog
from datetime import datetime
import json

audit_bp = Blueprint('audit', __name__)

@audit_bp.route('/list', methods=['GET'])
@login_required
def list_audit_logs():
    """获取审计日志列表"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    action = request.args.get('action')
    resource_type = request.args.get('resource_type')
    
    query = AuditLog.query
    
    if action:
        query = query.filter_by(action=action)
    if resource_type:
        query = query.filter_by(resource_type=resource_type)
    
    pagination = query.order_by(AuditLog.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    result = []
    for log in pagination.items:
        result.append({
            'id': log.id,
            'action': log.action,
            'resource_type': log.resource_type,
            'resource_id': log.resource_id,
            'user_id': log.user_id,
            'user_name': log.user_name,
            'ip_address': log.ip_address,
            'details': log.details,
            'created_at': log.created_at.isoformat()
        })
    
    return jsonify({
        'success': True,
        'data': result,
        'pagination': {
            'page': page,
            'per_page': per_page,
            'total': pagination.total,
            'pages': pagination.pages
        }
    })

@audit_bp.route('/export', methods=['GET'])
@login_required
def export_audit_logs():
    """导出审计日志"""
    # 这里实现日志导出功能
    return jsonify({
        'success': True,
        'message': '导出功能待实现'
    })
