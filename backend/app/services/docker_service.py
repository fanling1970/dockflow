"""
Docker 服务层
封装 Docker SDK 操作
"""
import docker
import json
from datetime import datetime

class DockerService:
    def __init__(self):
        self.client = docker.from_env()
    
    # ========== 容器操作 ==========
    
    def get_containers(self, all=False, filters=None):
        """获取容器列表"""
        try:
            containers = self.client.containers.list(all=all, filters=filters)
            result = []
            for c in containers:
                stats = c.stats(stream=False, one_shot=True)
                result.append({
                    'id': c.id[:12],
                    'name': c.name,
                    'image': c.image.short_id if c.image else '',
                    'status': c.status.split(' ')[0] if c.status else 'unknown',
                    'ports': str(c.ports),
                    'labels': str(c.labels),
                    'cpu_usage': stats.get('cpu_percent', 0) if stats else 0,
                    'memory_usage': stats.get('mem_usage', 0) if stats else 0,
                    'memory_limit': stats.get('mem_limit', 0) if stats else 0,
                    'created_at': datetime.fromtimestamp(c.attrs['Created']).isoformat(),
                    'updated_at': datetime.fromtimestamp(c.attrs['Updated']).isoformat() if c.attrs.get('Updated') else None
                })
            return result
        except Exception as e:
            return []
    
    def get_container(self, container_id):
        """获取单个容器详情"""
        try:
            container = self.client.containers.get(container_id)
            stats = container.stats(stream=False, one_shot=True)
            return {
                'id': container.id[:12],
                'name': container.name,
                'image': container.image.short_id if container.image else '',
                'status': container.status,
                'ports': str(container.ports),
                'labels': str(container.labels),
                'cpu_usage': stats.get('cpu_percent', 0) if stats else 0,
                'memory_usage': stats.get('mem_usage', 0) if stats else 0,
                'memory_limit': stats.get('mem_limit', 0) if stats else 0,
                'created_at': datetime.fromtimestamp(container.attrs['Created']).isoformat(),
                'updated_at': datetime.fromtimestamp(container.attrs['Updated']).isoformat() if container.attrs.get('Updated') else None
            }
        except Exception as e:
            return None
    
    def container_action(self, container_id, action):
        """执行容器操作（start/stop/restart/remove/inspect/logs）"""
        try:
            container = self.client.containers.get(container_id)
            
            if action == 'start':
                container.start()
            elif action == 'stop':
                container.stop()
            elif action == 'restart':
                container.restart()
            elif action == 'remove':
                container.remove()
            elif action == 'inspect':
                return container.attrs
            elif action == 'logs':
                return container.logs(stream=True, tail=100)
            elif action == 'exec':
                return container.exec_run(action)
            
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    # ========== 镜像操作 ==========
    
    def get_images(self, all=False, filters=None):
        """获取镜像列表"""
        try:
            images = self.client.images.list(all=all, filters=filters)
            result = []
            for img in images:
                result.append({
                    'id': img.id[:12],
                    'name': img.repository,
                    'tag': img.tag if img.tag else 'latest',
                    'size': img.size,
                    'size_human': self.format_size(img.size),
                    'created_at': datetime.fromtimestamp(img.attrs['Created']).isoformat(),
                    'architecture': img.attrs.get('Architecture'),
                    'os': img.attrs.get('Os')
                })
            return result
        except Exception as e:
            return []
    
    def pull_image(self, image_name):
        """拉取镜像"""
        try:
            images = self.client.images.pull(image_name)
            return {
                'id': images[0].id[:12],
                'name': images[0].repository,
                'tag': images[0].tag,
                'size': images[0].size
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def delete_image(self, image_id):
        """删除镜像"""
        try:
            self.client.images.get(image_id).remove()
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    # ========== 网络操作 ==========
    
    def get_networks(self, filters=None):
        """获取网络列表"""
        try:
            networks = self.client.networks.list(filters=filters)
            result = []
            for n in networks:
                result.append({
                    'id': n.id[:12],
                    'name': n.name,
                    'driver': n.driver,
                    'scope': n.scope,
                    'internal': n.internal,
                    'enable_ipv6': n.enable_ipv6,
                    'ipam_driver': n.ipam.driver if n.ipam else 'default',
                    'created_at': datetime.fromtimestamp(n.attrs['Created']).isoformat()
                })
            return result
        except Exception as e:
            return []
    
    def create_network(self, name, **kwargs):
        """创建网络"""
        try:
            network = self.client.networks.create(name=name, **kwargs)
            return {
                'id': network.id[:12],
                'name': network.name,
                'driver': network.driver,
                'scope': network.scope,
                'created_at': datetime.fromtimestamp(network.attrs['Created']).isoformat()
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def delete_network(self, network_id):
        """删除网络"""
        try:
            self.client.networks.get(network_id).remove()
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    # ========== 卷操作 ==========
    
    def get_volumes(self, filters=None):
        """获取卷列表"""
        try:
            volumes = self.client.volumes.list(filters=filters)
            result = []
            for v in volumes:
                result.append({
                    'id': v.id[:12],
                    'name': v.name,
                    'driver': v.driver,
                    'scope': v.scope,
                    'mountpoint': v.mountpoint,
                    'labels': str(v.labels),
                    'created_at': datetime.fromtimestamp(v.attrs['Created']).isoformat()
                })
            return result
        except Exception as e:
            return []
    
    def create_volume(self, name, **kwargs):
        """创建卷"""
        try:
            volume = self.client.volumes.create(name=name, **kwargs)
            return {
                'id': volume.id[:12],
                'name': volume.name,
                'driver': volume.driver,
                'scope': volume.scope,
                'created_at': datetime.fromtimestamp(volume.attrs['Created']).isoformat()
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def delete_volume(self, volume_id):
        """删除卷"""
        try:
            self.client.volumes.get(volume_id).remove()
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    # ========== 辅助方法 ==========
    
    def format_size(self, size_bytes):
        """格式化大小"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} PB"
