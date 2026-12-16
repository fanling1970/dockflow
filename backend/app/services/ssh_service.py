"""
SSH 服务层
封装 SSH 连接操作
"""
import asyncssh

class SSHService:
    def __init__(self):
        self.config = None
        self.client = None
    
    def load_config(self):
        """加载 SSH 配置"""
        from app.config import Config
        self.config = Config()
    
    def connect(self):
        """建立 SSH 连接"""
        self.load_config()
        self.client = SSHClient(
            host=self.config.SSH_HOST,
            port=self.config.SSH_PORT,
            username=self.config.SSH_USER,
            password=self.config.SSH_PASSWORD,
            key_path=self.config.SSH_KEY_PATH
        )
        return self.client.connect()
    
    def disconnect(self):
        """断开 SSH 连接"""
        if self.client:
            self.client.close()
            self.client = None
    
    def execute_command(self, command):
        """执行远程命令"""
        if not self.client:
            return {'success': False, 'error': '未连接'}
        
        result = self.client.execute_command(command)
        return {
            'success': result['exit_status'] == 0,
            'stdout': result['stdout'],
            'stderr': result['stderr'],
            'exit_status': result['exit_status']
        }
    
    def deploy_docker(self):
        """部署 Docker 容器"""
        return self.execute_command('docker-compose up -d')
    
    def stop_docker(self):
        """停止 Docker 容器"""
        return self.execute_command('docker-compose down')
    
    def check_docker_status(self):
        """检查 Docker 状态"""
        return self.execute_command('docker info')
    
    def docker_ps(self, all=False):
        """获取 Docker 容器列表"""
        cmd = 'docker ps'
        if all:
            cmd += ' -a'
        return self.execute_command(cmd)
    
    def docker_images(self, all=False):
        """获取 Docker 镜像列表"""
        cmd = 'docker images'
        if all:
            cmd += ' -a'
        return self.execute_command(cmd)
