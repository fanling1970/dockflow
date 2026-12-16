from flask import Blueprint, request, jsonify
from flask_socketio import emit
import asyncio

ssh_bp = Blueprint('ssh', __name__)

@ssh_bp.route('/connect', methods=['POST'])
def connect():
    """建立 SSH 连接"""
    return jsonify({
        'success': True,
        'message': '连接成功'
    })

@ssh_bp.route('/disconnect', methods=['POST'])
def disconnect():
    """断开 SSH 连接"""
    return jsonify({
        'success': True,
        'message': '已断开'
    })

@ssh_bp.route('/execute', methods=['POST'])
def execute():
    """执行远程命令"""
    data = request.get_json()
    command = data.get('command')
    
    if not command:
        return jsonify({
            'success': False,
            'message': '缺少命令'
        }), 400
    
    result = ssh_service.execute_command(command)
    
    return jsonify({
        'success': result.get('success', False),
        'stdout': result.get('stdout', ''),
        'stderr': result.get('stderr', ''),
        'exit_status': result.get('exit_status', -1)
    })
