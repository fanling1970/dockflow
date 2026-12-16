"""
SSH 客户端
"""
import asyncssh
import os
from pathlib import Path

class SSHClient:
    def __init__(self, host, port=22, username='root', password='', key_path=''):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.key_path = key_path
        self._connection = None
    
    async def connect(self):
        """建立 SSH 连接"""
        key = None
        if self.key_path:
            key = asyncssh.PublicKey.from_private_key_file(self.key_path)
        
        self._connection = await asyncssh.connect(
            hostname=self.host,
            port=self.port,
            username=self.username,
            password=self.password if not self.key_path else None,
            known_hosts=None,
            key=key
        )
        return self._connection
    
    def close(self):
        """断开连接"""
        if self._connection:
            self._connection.close()
    
    async def execute_command(self, command):
        """执行远程命令"""
        if not self._connection:
            return {'success': False, 'error': '未连接', 'stdout': '', 'stderr': ''}
        
        stdin = None
        try:
            proc = await self._connection.create_process(command, stdin=stdin)
            stdout, stderr = await proc.read()
            exit_status = await proc.wait()
            
            return {
                'success': exit_status == 0,
                'stdout': stdout.decode('utf-8', errors='ignore'),
                'stderr': stderr.decode('utf-8', errors='ignore'),
                'exit_status': exit_status
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'stdout': '',
                'stderr': ''
            }
