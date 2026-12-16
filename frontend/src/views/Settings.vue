<template>
  <div class="settings-page">
    <el-row :gutter="20">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>用户设置</span>
          </template>
          
          <el-form :model="userSettings" label-width="100px">
            <el-form-item label="用户名">
              <el-input v-model="userSettings.username" disabled />
            </el-form-item>
            <el-form-item label="角色">
              <el-select v-model="userSettings.role" disabled>
                <el-option label="管理员" value="admin" />
                <el-option label="普通用户" value="user" />
              </el-select>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>Docker 配置</span>
          </template>
          
          <el-form :model="dockerSettings" label-width="100px">
            <el-form-item label="Docker 地址">
              <el-input v-model="dockerSettings.dockerHost" />
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>SSH 配置</span>
          </template>
          
          <el-form :model="sshSettings" label-width="100px">
            <el-form-item label="宿主机 IP">
              <el-input v-model="sshSettings.host" />
            </el-form-item>
            <el-form-item label="SSH 端口">
              <el-input v-model="sshSettings.port" type="number" />
            </el-form-item>
            <el-form-item label="用户名">
              <el-input v-model="sshSettings.username" />
            </el-form-item>
            <el-form-item label="密码">
              <el-input v-model="sshSettings.password" type="password" show-password />
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>界面设置</span>
          </template>
          
          <el-form :model="uiSettings" label-width="100px">
            <el-form-item label="主题">
              <el-select v-model="uiSettings.theme" @change="handleThemeChange">
                <el-option label="浅色" value="light" />
                <el-option label="深色" value="dark" />
              </el-select>
            </el-form-item>
            <el-form-item label="语言">
              <el-select v-model="uiSettings.language">
                <el-option label="中文" value="zh-CN" />
                <el-option label="英文" value="en-US" />
              </el-select>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>保存设置</span>
          </template>
          
          <div style="text-align: center;">
            <el-button type="primary" size="large" @click="handleSave">保存</el-button>
            <el-button @click="$router.back()">取消</el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'

const userSettings = reactive({
  username: 'admin',
  role: 'admin'
})

const dockerSettings = reactive({
  dockerHost: 'unix:///var/run/docker.sock'
})

const sshSettings = reactive({
  host: '192.168.100.1',
  port: '22',
  username: 'root',
  password: ''
})

const uiSettings = reactive({
  theme: 'light',
  language: 'zh-CN'
})

function handleThemeChange() {
  document.documentElement.setAttribute('data-theme', uiSettings.theme)
  localStorage.setItem('theme', uiSettings.theme)
  ElMessage.success('主题已切换')
}

function handleSave() {
  const theme = localStorage.getItem('theme') || 'light'
  uiSettings.theme = theme
  document.documentElement.setAttribute('data-theme', theme)
  ElMessage.success('设置已保存')
}

onMounted(() => {
  const savedTheme = localStorage.getItem('theme')
  if (savedTheme) {
    uiSettings.theme = savedTheme
    document.documentElement.setAttribute('data-theme', savedTheme)
  }
})
</script>

<style scoped>
.settings-page {
  padding: 20px;
}
</style>
