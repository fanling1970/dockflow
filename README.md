# Docker 管理面板 - DockFlow

Docker 管理面板，提供容器、镜像、网络、存储卷、Compose 等 Docker 资源的可视化管理和操作。

## 功能特性

- ✅ 容器管理：启动、停止、重启、删除、查看日志
- ✅ 镜像管理：拉取、删除镜像
- ✅ Compose 管理：一键启动/停止 Compose 服务
- ✅ 网络管理：创建、删除 Docker 网络
- ✅ 存储卷管理：创建、删除 Docker 卷
- ✅ 文件管理：宿主机文件浏览、上传、下载、删除
- ✅ 计划任务：定时执行 Docker 命令
- ✅ 日志审计：记录所有操作日志
- ✅ SSH 控制台：直接连接宿主机执行命令
- ✅ 多主题支持：浅色/深色主题切换

## 技术栈

- 后端：Python Flask + Docker SDK
- 前端：Vue 3 + Element Plus
- 数据库：SQLite
- 部署：Docker

## 快速开始

### 方式一：使用 Docker Compose

```bash
# 克隆项目
git clone https://github.com/fanling1970/dockflow.git
cd dockflow

# 复制环境变量文件
cp .env.example .env

# 编辑环境变量（修改 SSH 密码等）
nano .env

# 启动服务
docker-compose up -d

# 访问 http://localhost:5000
```

### 方式二：直接运行

```bash
# 进入后端目录
cd backend

# 安装依赖
pip install -r requirements.txt

# 启动服务
python app/__init__.py
```

前端需要单独启动：

```bash
cd frontend
npm install
npm run dev
```

## 默认账号

- 用户名：admin
- 密码：admin123

## 菜单说明

1. **首页**：Dashboard 概览
2. **容器管理**：管理 Docker 容器
3. **Compose 管理**：管理 Docker Compose 服务
4. **镜像管理**：管理 Docker 镜像
5. **网络管理**：管理 Docker 网络
6. **存储卷管理**：管理 Docker 卷
7. **文件管理**：宿主机文件管理
8. **计划任务**：定时任务管理
9. **日志审计**：操作日志审计
10. **控制台**：SSH 连接宿主机
11. **设置**：系统设置

## 架构图

```
┌─────────────────┐
│   Vue 前端      │ (Port 3000)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Flask 后端     │ (Port 5000)
│   Docker SDK    │
│   SSH Service   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Docker       │
│   宿主机资源     │
└─────────────────┘
```

## 开发计划

- [ ] 完善容器详情页（自动更新检测）
- [ ] 完善文件管理功能
- [ ] 完善计划任务功能
- [ ] 添加 WebSocket 实时更新
- [ ] 添加更多主题样式
- [ ] 添加权限管理

## License

MIT
