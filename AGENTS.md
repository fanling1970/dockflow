# AGENTS.md

> 项目记忆文件：LocModel Agent 每次开始任务都会先读它，新对话也能接着之前的进度做。可以直接编辑。

## 项目概况

DockFlow 是一个 Docker 资源可视化管理面板，提供容器、镜像、网络、存储卷、Compose 等 Docker 资源的统一管理和操作界面。同时也提供宿主机文件管理、SSH 控制台、计划任务等功能，面向系统管理员和开发者的 Docker 日常运维需求。

**技术栈**：
- 后端：Python Flask 3.0 + Docker SDK + SQLite 数据库
- 前端：Vue 3 + Element Plus + Vite
- SSH 连接：Paramiko/AsyncSSH
- 部署：Docker Compose

**核心功能**：
- 容器管理：启动、停止、重启、删除、查看日志
- 镜像管理：拉取、删除镜像
- Compose 管理：一键启动/停止 Compose 服务
- 网络管理：创建、删除 Docker 网络
- 存储卷管理：创建、删除 Docker 卷
- 文件管理：宿主机文件浏览、上传、下载、删除
- 计划任务：定时执行 Docker 命令
- 日志审计：记录所有操作日志
- SSH 控制台：直接连接宿主机执行命令
- 主题切换：浅色/深色主题

## 目录结构

```
E:\GitHub\DockFlow\
├── backend/                  # 后端 Flask 应用
│   ├── app/
│   │   ├── models/          # 数据模型（用户、容器、镜像、网络、卷、任务、审计日志等）
│   │   ├── routes/          # API 路由（auth、container、image、network、volume、file、task、audit、ssh 等）
│   │   ├── services/        # 业务服务（docker_service、ssh_service 等）
│   │   ├── __init__.py      # Flask 应用入口
│   │   └── config.py        # 配置
│   ├── instance/            # SQLite 数据库文件
│   └── requirements.txt     # Python 依赖
├── frontend/                # 前端 Vue 应用
│   ├── src/
│   │   ├── views/          # Vue 页面组件（Dashboard、Container、Compose、Image、Network、Volume、File、Task、Audit、SSHConsole、Settings 等）
│   │   ├── api/            # API 接口封装
│   │   ├── router/         # 路由配置
│   │   └── style.css       # 全局样式
│   ├── index.html
│   └── package.json        # Node.js 依赖
├── docker/
│   └── Dockerfile          # 后端 Docker 镜像
├── docker-compose.yml      # 一键启动配置
├── .env                    # 环境变量
└── README.md               # 项目说明
```

## 运行与测试

### 方式一：使用 Docker Compose（推荐）

```bash
# 进入项目目录
cd E:\GitHub\DockFlow

# 复制环境变量模板
cp .env.example .env

# 编辑环境变量（根据需要修改 SSH 密码等）
notepad .env

# 启动服务
docker-compose up -d

# 访问 http://localhost:5000
# 默认账号：admin / admin123
```

### 方式二：直接运行

```bash
# 后端
cd E:\GitHub\DockFlow\backend
pip install -r requirements.txt
python app/__init__.py

# 前端（另起一个命令行）
cd E:\GitHub\DockFlow\frontend
npm install
npm run dev
```

### 默认账号
- 用户名：admin
- 密码：admin123

## 项目约定

- UI 完全参照 dpanel 风格，菜单布局、表格布局（勾选框）、弹窗样式需统一
- 所有功能模块采用统一界面规范
- 主题支持浅色/深色切换（浅色默认）
- 文件操作针对宿主机文件系统
- SSH 控制台连接宿主机，执行 Docker 命令
- 计划任务支持定时执行 Docker 命令
- 日志审计记录所有用户操作
- 菜单按钮样式需统一（size="small" + 固定宽度 + 统一间距）
- 弹窗（Dialog）需统一样式（header 下划线、padding 20px）

## 需求清单

- [x] 设计一个 Docker 管理面板，包含首页、容器管理、compose 管理、镜像管理、网络管理、存储卷管理、文件管理、计划任务、日志审计、设置 10 个功能模块
- [x] Docker 管理面板增加控制台功能（连接宿主机）和文件管理功能（管理宿主机文件）
- [x] 容器、compose、镜像、网络、存储卷、文件、计划任务采用统一界面（参考 dpanel 界面，菜单布局、表格布局要有勾选框）
- [x] 所有菜单按钮统一规格，添加自定义主题（参考 dpanel），弹出页参考 dpanel 样式
  - 还需：统一菜单按钮规格（当前各模块按钮样式不一致，需统一 size="small" 和固定宽度）
  - 还需：添加自定义主题功能（当前只有浅色默认，无主题切换，需添加主题设置页）
  - 还需：弹出页样式标准化（统一 Dialog 样式：header 下划线、body padding、footer 按钮间距）
- [x] 统一菜单按钮规格，添加自定义主题（参考 dpanel），弹出页参考 dpanel 样式
- [x] 使用新的docker-compose.yml services: dockflow: image: ghcr.io/fanling1970/dockflow:arm64 container_name: dockflow restart: unless-stopped pid: host privileged: true volumes: - /var/run/docker.sock:/var/run/docker.sock - /mnt/mmcblk0p27/my-apps/dockfolw/dockflow-data:/app/dockflow-data - /:/host environment: - TZ=Asia/Shanghai ports: - "15000:5000"
- [x] 所有菜单按钮统一规格，添加自定义主题（参考 dpanel），弹出页参考 dpanel 样式
