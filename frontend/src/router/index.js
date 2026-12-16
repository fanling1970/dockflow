import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    component: () => import('@/views/Dashboard.vue'),
    name: 'Dashboard',
    meta: { title: '首页' }
  },
  {
    path: '/container',
    component: () => import('@/views/Container.vue'),
    name: 'Container',
    meta: { title: '容器管理' }
  },
  {
    path: '/compose',
    component: () => import('@/views/Compose.vue'),
    name: 'Compose',
    meta: { title: 'Compose 管理' }
  },
  {
    path: '/image',
    component: () => import('@/views/Image.vue'),
    name: 'Image',
    meta: { title: '镜像管理' }
  },
  {
    path: '/network',
    component: () => import('@/views/Network.vue'),
    name: 'Network',
    meta: { title: '网络管理' }
  },
  {
    path: '/volume',
    component: () => import('@/views/Volume.vue'),
    name: 'Volume',
    meta: { title: '存储卷管理' }
  },
  {
    path: '/file',
    component: () => import('@/views/File.vue'),
    name: 'File',
    meta: { title: '文件管理' }
  },
  {
    path: '/task',
    component: () => import('@/views/Task.vue'),
    name: 'Task',
    meta: { title: '计划任务' }
  },
  {
    path: '/audit',
    component: () => import('@/views/Audit.vue'),
    name: 'Audit',
    meta: { title: '日志审计' }
  },
  {
    path: '/settings',
    component: () => import('@/views/Settings.vue'),
    name: 'Settings',
    meta: { title: '设置' }
  },
  {
    path: '/ssh-console',
    component: () => import('@/views/SSHConsole.vue'),
    name: 'SSHConsole',
    meta: { title: '控制台' }
  },
  // 登录页
  {
    path: '/login',
    component: () => import('@/views/Login.vue'),
    name: 'Login',
    meta: { title: '登录' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  
  if (to.path === '/login') {
    next()
  } else {
    if (token) {
      next()
    } else {
      next('/login')
    }
  }
})

export default router
