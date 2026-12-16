<template>
  <el-container class="dashboard-container">
    <el-header>
      <div class="header-left">
        <el-icon size="24"><House /></el-icon>
        <span class="logo">DockFlow</span>
      </div>
      <div class="header-right">
        <el-dropdown>
          <span class="user-info">
            <el-icon><User /></el-icon>
            <span>{{ currentUsername }}</span>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item @click="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </el-header>
    
    <el-container>
      <el-aside width="220px">
        <el-menu
          :default-active="activeMenu"
          router
          background-color="#304156"
          text-color="#bfcbd9"
          active-text-color="#409eff"
        >
          <el-menu-item index="/">
            <el-icon><House /></el-icon>
            <span>首页</span>
          </el-menu-item>
          
          <el-menu-item index="/container">
            <el-icon><Monitor /></el-icon>
            <span>容器管理</span>
          </el-menu-item>
          
          <el-menu-item index="/compose">
            <el-icon><Document /></el-icon>
            <span>Compose 管理</span>
          </el-menu-item>
          
          <el-menu-item index="/image">
            <el-icon><Picture /></el-icon>
            <span>镜像管理</span>
          </el-menu-item>
          
          <el-menu-item index="/network">
            <el-icon><Connection /></el-icon>
            <span>网络管理</span>
          </el-menu-item>
          
          <el-menu-item index="/volume">
            <el-icon><FolderOpened /></el-icon>
            <span>存储卷管理</span>
          </el-menu-item>
          
          <el-menu-item index="/file">
            <el-icon><Files /></el-icon>
            <span>文件管理</span>
          </el-menu-item>
          
          <el-menu-item index="/task">
            <el-icon><Timer /></el-icon>
            <span>计划任务</span>
          </el-menu-item>
          
          <el-menu-item index="/audit">
            <el-icon><Document /></el-icon>
            <span>日志审计</span>
          </el-menu-item>
          
          <el-menu-item index="/ssh-console">
            <el-icon><Monitor /></el-icon>
            <span>控制台</span>
          </el-menu-item>
          
          <el-menu-item index="/settings">
            <el-icon><Setting /></el-icon>
            <span>设置</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { House, User, Monitor, Document, Picture, Connection, FolderOpened, Files, Timer, Setting } from '@element-plus/icons-vue'
import { authAPI } from '@/api'
import { ElMessage } from 'element-plus'

const router = useRouter()
const currentUsername = ref('')
const activeMenu = ref('/')

onMounted(() => {
  loadCurrentUser()
})

async function loadCurrentUser() {
  try {
    const response = await authAPI.getCurrentUser()
    if (response.success) {
      currentUsername.value = response.user.username
    }
  } catch (error) {
    ElMessage.error('加载用户信息失败')
  }
}

function logout() {
  localStorage.removeItem('token')
  ElMessage.success('已退出登录')
  router.push('/login')
}
</script>

<style scoped>
.dashboard-container {
  height: 100vh;
}

.el-header {
  background-color: #fff;
  box-shadow: 0 1px 4px rgba(0,21,41,.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.logo {
  font-size: 20px;
  font-weight: bold;
  color: #409eff;
}

.header-right {
  display: flex;
  align-items: center;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  padding: 8px 12px;
  border-radius: 4px;
}

.user-info:hover {
  background-color: #f5f7fa;
}

.el-aside {
  background-color: #304156;
}

.el-main {
  background-color: #f5f7fa;
}
</style>
