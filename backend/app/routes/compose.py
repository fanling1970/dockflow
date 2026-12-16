from flask import Blueprint, request, jsonify
from flask_login import login_required
import yaml
from app.services.docker_service import DockerService
from app.models.compose import Compose
from app.models.audit_log import AuditLog
from datetime import datetime

compose_bp = Blueprint('compose', __name__)
docker_service = DockerService()

@compose_bp.route('/list', methods=['GET'])
@login_required
def list_composes():
    """获取 compose 列表"""
    composes = Compose.query.all()
    
    result = []
    for c in composes:
        result.append({
            'id': c.id,
            'name': c.name,
            'file_path': c.file_path,
            'status': c.status,
            'services': c.services,
            'created_at': c.created_at.isoformat(),
            'updated_at': c.updated_at.isoformat() if c.updated_at else None
        })
    
    return jsonify({
        'success': True,
        'data': result
    })

@compose_bp.route('/create', methods=['POST'])
@login_required
def create_compose():
    """创建 compose"""
    data = request.get_json()
    name = data.get('name')
    content = data.get('content')
    file_path = data.get('file_path')
    
    if not name or not content:
        return jsonify({
            'success': False,
            'message': '缺少必要参数'
        }), 400
    
    # 解析 YAML 获取服务信息
    try:
        services_info = yaml.safe_load(content)
        if isinstance(services_info, dict):
            services = services_info
        else:
            services = {}
    except:
        services = {}
    
    compose = Compose(
        name=name,
        file_path=file_path,
        content=content,
        services=json.dumps(services),
        status='created'
    )
    db.session.add(compose)
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='create',
        resource_type='compose',
        resource_id=name,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'name': name, 'file_path': file_path})
    )
    
    return jsonify({
        'success': True,
        'data': {
            'id': compose.id,
            'name': compose.name,
            'file_path': compose.file_path
        }
    })

@compose_bp.route('/<compose_id>', methods=['GET'])
@login_required
def get_compose(compose_id):
    """获取 compose 详情"""
    compose = Compose.query.get_or_404(compose_id)
    
    return jsonify({
        'success': True,
        'data': {
            'id': compose.id,
            'name': compose.name,
            'file_path': compose.file_path,
            'content': compose.content,
            'services': compose.services,
            'status': compose.status,
            'created_at': compose.created_at.isoformat(),
            'updated_at': compose.updated_at.isoformat() if compose.updated_at else None
        }
    })

@compose_bp.route('/<compose_id>/start', methods=['POST'])
@login_required
def start_compose(compose_id):
    """启动 compose"""
    compose = Compose.query.get_or_404(compose_id)
    
    # 这里应该调用 Docker Compose API
    result = docker_service.start_compose(compose.file_path)
    
    compose.status = 'running'
    compose.updated_at = datetime.utcnow()
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='start',
        resource_type='compose',
        resource_id=compose.name,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'compose_id': compose_id})
    )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@compose_bp.route('/<compose_id>/stop', methods=['POST'])
@login_required
def stop_compose(compose_id):
    """停止 compose"""
    compose = Compose.query.get_or_404(compose_id)
    
    result = docker_service.stop_compose(compose.file_path)
    
    compose.status = 'stopped'
    compose.updated_at = datetime.utcnow()
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='stop',
        resource_type='compose',
        resource_id=compose.name,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'compose_id': compose_id})
    )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@compose_bp.route('/<compose_id>', methods=['DELETE'])
@login_required
def delete_compose(compose_id):
    """删除 compose"""
    compose = Compose.query.get_or_404(compose_id)
    
    db.session.delete(compose)
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='delete',
        resource_type='compose',
        resource_id=compose.name,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'compose_id': compose_id})
    )
    
    return jsonify({
        'success': True,
        'message': '删除成功'
    })
