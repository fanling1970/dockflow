from flask import Blueprint, request, jsonify, send_file
from flask_login import login_required
import os
import paramiko
from app.services.ssh_service import SSHService
from app.models.audit_log import AuditLog
from datetime import datetime
import io

file_bp = Blueprint('file', __name__)
ssh_service = SSHService()

@file_bp.route('/host/ls/<path:remote_path>', methods=['GET'])
@login_required
def list_remote_dir(remote_path):
    """列出远程目录"""
    result = ssh_service.execute_command(f'ls -la {remote_path}')
    
    if result.get('success'):
        # 记录审计日志
        AuditLog(
            action='list',
            resource_type='file',
            resource_id=remote_path,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'action': 'list', 'path': remote_path})
        )
        return jsonify({
            'success': True,
            'data': result['stdout'].strip().split('\n')
        })
    
    return jsonify({
        'success': False,
        'message': result.get('stderr', '操作失败')
    }), 500

@file_bp.route('/host/download/<path:remote_path>', methods=['GET'])
@login_required
def download_remote_file(remote_path):
    """下载远程文件"""
    # 确保路径安全
    remote_path = os.path.basename(remote_path)
    
    result = ssh_service.execute_command(f'cat {remote_path}')
    
    if result.get('success'):
        # 记录审计日志
        AuditLog(
            action='download',
            resource_type='file',
            resource_id=remote_path,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'action': 'download', 'path': remote_path})
        )
        
        # 返回文件内容
        return send_file(
            io.BytesIO(result['stdout'].encode('utf-8')),
            mimetype='text/plain',
            as_attachment=True,
            download_name=os.path.basename(remote_path)
        )
    
    return jsonify({
        'success': False,
        'message': result.get('stderr', '操作失败')
    }), 500

@file_bp.route('/host/upload', methods=['POST'])
@login_required
def upload_remote_file():
    """上传文件到远程"""
    file = request.files.get('file')
    remote_path = request.form.get('path')
    
    if not file or not remote_path:
        return jsonify({
            'success': False,
            'message': '缺少必要参数'
        }), 400
    
    # 确保路径安全
    remote_path = os.path.join('/', os.path.basename(remote_path))
    
    # 创建 SFTP 连接
    ssh = paramiko.SSHClient()
    ssh.load_system_host_keys()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    ssh.connect(
        hostname=ssh_service.config.SSH_HOST,
        port=ssh_service.config.SSH_PORT,
        username=ssh_service.config.SSH_USER,
        password=ssh_service.config.SSH_PASSWORD,
        key_filename=ssh_service.config.SSH_KEY_PATH if ssh_service.config.SSH_KEY_PATH else None,
        timeout=10
    )
    
    sftp = ssh.open_sftp()
    
    try:
        # 创建父目录
        parent_dir = os.path.dirname(remote_path)
        if parent_dir:
            sftp.mkdir(parent_dir, force=True)
        
        # 上传文件
        sftp.put(file.stream, remote_path)
        
        # 记录审计日志
        AuditLog(
            action='upload',
            resource_type='file',
            resource_id=remote_path,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'action': 'upload', 'path': remote_path, 'filename': file.filename})
        )
        
        return jsonify({
            'success': True,
            'message': '上传成功'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500
    finally:
        sftp.close()
        ssh.close()

@file_bp.route('/host/delete/<path:remote_path>', methods=['DELETE'])
@login_required
def delete_remote_file(remote_path):
    """删除远程文件"""
    # 确保路径安全
    remote_path = os.path.join('/', os.path.basename(remote_path))
    
    result = ssh_service.execute_command(f'rm -rf {remote_path}')
    
    if result.get('success'):
        # 记录审计日志
        AuditLog(
            action='delete',
            resource_type='file',
            resource_id=remote_path,
            user_id=current_user.id,
            user_name=current_user.username,
            details=json.dumps({'action': 'delete', 'path': remote_path})
        )
        return jsonify({
            'success': True,
            'message': '删除成功'
        })
    
    return jsonify({
        'success': False,
        'message': result.get('stderr', '操作失败')
    }), 500
