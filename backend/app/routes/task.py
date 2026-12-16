from flask import Blueprint, request, jsonify
from flask_login import login_required
import apscheduler
from app.models.task import Task
from app.models.audit_log import AuditLog
from datetime import datetime
import json
from app.services.docker_service import DockerService
from app.services.ssh_service import SSHService

task_bp = Blueprint('task', __name__)
docker_service = DockerService()
ssh_service = SSHService()

@task_bp.route('/list', methods=['GET'])
@login_required
def list_tasks():
    """获取任务列表"""
    tasks = Task.query.all()
    
    result = []
    for t in tasks:
        result.append({
            'id': t.id,
            'name': t.name,
            'cron_expression': t.cron_expression,
            'command': t.command,
            'description': t.description,
            'enabled': t.enabled,
            'last_run_at': t.last_run_at.isoformat() if t.last_run_at else None,
            'next_run_at': t.next_run_at.isoformat() if t.next_run_at else None,
            'created_at': t.created_at.isoformat(),
            'updated_at': t.updated_at.isoformat() if t.updated_at else None
        })
    
    return jsonify({
        'success': True,
        'data': result
    })

@task_bp.route('/create', methods=['POST'])
@login_required
def create_task():
    """创建任务"""
    data = request.get_json()
    name = data.get('name')
    cron_expression = data.get('cron_expression')
    command = data.get('command')
    description = data.get('description', '')
    enabled = data.get('enabled', True)
    
    task = Task(
        name=name,
        cron_expression=cron_expression,
        command=command,
        description=description,
        enabled=enabled
    )
    db.session.add(task)
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='create',
        resource_type='task',
        resource_id=name,
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'name': name, 'cron_expression': cron_expression})
    )
    
    return jsonify({
        'success': True,
        'data': {
            'id': task.id,
            'name': task.name,
            'cron_expression': task.cron_expression
        }
    })

@task_bp.route('/<task_id>', methods=['PUT'])
@login_required
def update_task(task_id):
    """更新任务"""
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    
    if 'cron_expression' in data:
        task.cron_expression = data['cron_expression']
    if 'command' in data:
        task.command = data['command']
    if 'description' in data:
        task.description = data['description']
    if 'enabled' in data:
        task.enabled = data['enabled']
    if 'last_run_at' in data:
        task.last_run_at = data['last_run_at']
    if 'next_run_at' in data:
        task.next_run_at = data['next_run_at']
    
    task.updated_at = datetime.utcnow()
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='update',
        resource_type='task',
        resource_id=str(task_id),
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'task_id': task_id})
    )
    
    return jsonify({
        'success': True,
        'data': {
            'id': task.id,
            'name': task.name,
            'cron_expression': task.cron_expression
        }
    })

@task_bp.route('/<task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id):
    """删除任务"""
    task = Task.query.get_or_404(task_id)
    
    db.session.delete(task)
    db.session.commit()
    
    # 记录审计日志
    AuditLog(
        action='delete',
        resource_type='task',
        resource_id=str(task_id),
        user_id=current_user.id,
        user_name=current_user.username,
        details=json.dumps({'task_id': task_id})
    )
    
    return jsonify({
        'success': True,
        'message': '删除成功'
    })

@task_bp.route('/<task_id>/run', methods=['POST'])
@login_required
def run_task(task_id):
    """手动执行任务"""
    task = Task.query.get_or_404(task_id)
    
    if not task.enabled:
        return jsonify({
            'success': False,
            'message': '任务已禁用'
        }), 400
    
    # 执行命令
    result = docker_service.execute_command(task.command)
    
    if result.get('success'):
        task.last_run_at = datetime.utcnow()
        task.next_run_at = None
        db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='run',
            resource_type='task',
            resource_id=str(task_id),
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'task_id': task_id, 'command': task.command})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })
