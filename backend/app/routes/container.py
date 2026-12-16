from flask import Blueprint, request, jsonify, stream_with_context
from flask_login import login_required
import json
from app.services.docker_service import DockerService
from app.models.container import Container
from app.models.audit_log import AuditLog
from datetime import datetime

container_bp = Blueprint('container', __name__)
docker_service = DockerService()

@container_bp.route('/list', methods=['GET'])
@login_required
def list_containers():
    """获取容器列表"""
    all = request.args.get('all', 'false').lower() == 'true'
    filters = request.args.get('filters', '')
    
    containers = docker_service.get_containers(all=all, filters=filters)
    
    return jsonify({
        'success': True,
        'data': containers
    })

@container_bp.route('/<container_id>', methods=['GET'])
@login_required
def get_container(container_id):
    """获取容器详情"""
    container = docker_service.get_container(container_id)
    
    if container:
        # 保存到数据库
        db_container = Container.query.filter_by(name=container['name']).first()
        if not db_container:
            db_container = Container(
                name=container['name'],
                image=container['image'],
                status=container['status'],
                ports=container['ports'],
                labels=container['labels'],
                cpu_usage=container['cpu_usage'],
                memory_usage=container['memory_usage'],
                memory_limit=container['memory_limit'],
                created_at=container['created_at'],
                updated_at=container['updated_at']
            )
            db.session.add(db_container)
            db.session.commit()
        
        return jsonify({
            'success': True,
            'data': container
        })
    
    return jsonify({
        'success': False,
        'message': '容器不存在'
    }), 404

@container_bp.route('/<container_id>/action', methods=['POST'])
@login_required
def container_action(container_id):
    """执行容器操作"""
    data = request.get_json()
    action = data.get('action')
    
    if not action:
        return jsonify({
            'success': False,
            'message': '缺少 action 参数'
        }), 400
    
    result = docker_service.container_action(container_id, action)
    
    # 记录审计日志
    AuditLog(
        action=action,
        resource_type='container',
        resource_id=container_id,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'container_id': container_id, 'action': action})
    )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@container_bp.route('/<container_id>/logs', methods=['GET'])
@login_required
def container_logs(container_id):
    """获取容器日志"""
    tail = request.args.get('tail', '100', type=int)
    
    def generate():
        logs = docker_service.get_logs(container_id, tail)
        for log in logs:
            yield log
    
    return jsonify({
        'success': True,
        'data': list(generate())
    })

@container_bp.route('/<container_id>/stats', methods=['GET'])
@login_required
def container_stats(container_id):
    """获取容器统计信息"""
    stats = docker_service.get_stats(container_id)
    
    return jsonify({
        'success': True,
        'data': stats
    })
