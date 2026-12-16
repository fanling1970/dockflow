from flask import Blueprint, request, jsonify
from flask_login import login_required
from app.services.docker_service import DockerService
from app.models.network import Network
from app.models.audit_log import AuditLog
from datetime import datetime

network_bp = Blueprint('network', __name__)
docker_service = DockerService()

@network_bp.route('/list', methods=['GET'])
@login_required
def list_networks():
    """获取网络列表"""
    networks = docker_service.get_networks()
    
    # 保存到数据库
    db_networks = []
    for net in networks:
        db_net = Network.query.filter_by(name=net['name']).first()
        if not db_net:
            db_net = Network(
                name=net['name'],
                driver=net['driver'],
                scope=net['scope'],
                internal=net['internal'],
                enable_ipv6=net['enable_ipv6'],
                ipam_driver=net['ipam_driver'],
                created_at=net['created_at']
            )
            db.session.add(db_net)
            db_networks.append(db_net)
        else:
            db_networks.append(db_net)
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'data': db_networks
    })

@network_bp.route('/create', methods=['POST'])
@login_required
def create_network():
    """创建网络"""
    data = request.get_json()
    name = data.get('name')
    driver = data.get('driver', 'bridge')
    scope = data.get('scope', 'local')
    internal = data.get('internal', False)
    enable_ipv6 = data.get('enable_ipv6', False)
    ipam_driver = data.get('ipam_driver', 'default')
    
    result = docker_service.create_network(
        name=name,
        driver=driver,
        scope=scope,
        internal=internal,
        enable_ipv6=enable_ipv6,
        ipam_driver=ipam_driver
    )
    
    if result.get('success'):
        # 保存到数据库
        db_net = Network(
            name=result['name'],
            driver=result['driver'],
            scope=result['scope'],
            internal=result.get('internal', False),
            enable_ipv6=result.get('enable_ipv6', False),
            ipam_driver=result['ipam_driver'],
            created_at=result['created_at']
        )
        db.session.add(db_net)
        db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='create',
            resource_type='network',
            resource_id=name,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'name': name, 'driver': driver})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })

@network_bp.route('/delete/<network_id>', methods=['DELETE'])
@login_required
def delete_network(network_id):
    """删除网络"""
    result = docker_service.delete_network(network_id)
    
    if result.get('success'):
        # 从数据库删除
        db_net = Network.query.filter_by(id=network_id).first()
        if db_net:
            db.session.delete(db_net)
            db.session.commit()
        
        # 记录审计日志
        AuditLog(
            action='delete',
            resource_type='network',
            resource_id=network_id,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'network_id': network_id})
        )
    
    return jsonify({
        'success': result.get('success', False),
        'data': result
    })
