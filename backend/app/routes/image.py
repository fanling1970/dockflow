from flask import Blueprint, request, jsonify
from flask_login import login_required
from app.services.docker_service import DockerService
from app.models.image import Image
from app.models.audit_log import AuditLog
from datetime import datetime

image_bp = Blueprint('image', __name__)
docker_service = DockerService()

@image_bp.route('/list', methods=['GET'])
@login_required
def list_images():
    """获取镜像列表"""
    all = request.args.get('all', 'false').lower() == 'true'
    filters = request.args.get('filters', '')
    
    images = docker_service.get_images(all=all, filters=filters)
    
    # 保存到数据库
    db_images = []
    for img in images:
        db_img = Image.query.filter_by(name=img['name'], tag=img['tag']).first()
        if not db_img:
            db_img = Image(
                name=img['name'],
                tag=img['tag'],
                size=img['size'],
                size_human=img['size_human'],
                created_at=img['created_at'],
                architecture=img.get('architecture'),
                os=img.get('os')
            )
            db.session.add(db_img)
            db_images.append(db_img)
        else:
            db_images.append(db_img)
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': db_images
    })

@image_bp.route('/pull', methods=['POST'])
@login_required
def pull_image():
    """拉取镜像"""
    data = request.get_json()
    image_name = data.get('image_name')
    
    result = docker_service.pull_image(image_name)
    
    if result.get('success'):
        # 保存到数据库
        db_img = Image.query.filter_by(name=result['name'], tag=result['tag']).first()
        if not db_img:
            db_img = Image(
                name=result['name'],
                tag=result['tag'],
                size=result['size'],
                size_human=docker_service.format_size(result['size']),
                created_at=datetime.utcnow()
            )
            db.session.add(db_img)
            db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='pull',
            resource_type='image',
            resource_id=result['name'],
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'image_name': image_name})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@image_bp.route('/delete/<image_id>', methods=['DELETE'])
@login_required
def delete_image(image_id):
    """删除镜像"""
    result = docker_service.delete_image(image_id)
    
    if result.get('success'):
        # 从数据库删除
        db_img = Image.query.filter_by(id=image_id).first()
        if db_img:
            db.session.delete(db_img)
            db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='delete',
            resource_type='image',
            resource_id=image_id,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'image_id': image_id})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })
