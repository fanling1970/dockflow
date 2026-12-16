from flask import Blueprint, request, jsonify
from flask_login import login_required
from app.services.docker_service import DockerService
from app.models.volume import Volume
from app.models.audit_log import AuditLog
from datetime import datetime

volume_bp = Blueprint('volume', __name__)
docker_service = DockerService()

@volume_bp.route('/list', methods=['GET'])
@login_required
def list_volumes():
    """获取卷列表"""
    volumes = docker_service.get_volumes()
    
    # 保存到数据库
    db_volumes = []
    for vol in volumes:
        db_vol = Volume.query.filter_by(name=vol['name']).first()
        if not db_vol:
            db_vol = Volume(
                name=vol['name'],
                driver=vol['driver'],
                scope=vol['scope'],
                mountpoint=vol['mountpoint'],
                labels=vol['labels'],
                created_at=vol['created_at']
            )
            db.session.add(db_vol)
            db_volumes.append(db_vol)
        else:
            db_volumes.append(db_vol)
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': db_volumes
    })

@volume_bp.route('/create', methods=['POST'])
@login_required
def create_volume():
    """创建卷"""
    data = request.get_json()
    name = data.get('name')
    driver = data.get('driver', 'local')
    scope = data.get('scope', 'local')
    
    result = docker_service.create_volume(
        name=name,
        driver=driver,
        scope=scope
    )
    
    if result.get('success'):
        # 保存到数据库
        db_vol = Volume(
            name=result['name'],
            driver=result['driver'],
            scope=result['scope'],
            mountpoint=result.get('mountpoint'),
            labels=result.get('labels', '{}'),
            created_at=result['created_at']
        )
        db.session.add(db_vol)
        db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='create',
            resource_type='volume',
            resource_id=name,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'name': name, 'driver': driver})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@volume_bp.route('/delete/<volume_id>', methods=['DELETE'])
@login_required
def delete_volume(volume_id):
    """删除卷"""
    result = docker_service.delete_volume(volume_id)
    
    if result.get('success'):
        # 从数据库删除
        db_vol = Volume.query.filter_by(id=volume_id).first()
        if db_vol:
            db.session.delete(db_vol)
            db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='delete',
            resource_type='volume',
            resource_id=volume_id,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'volume_id': volume_id})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })
