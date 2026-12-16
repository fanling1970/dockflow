<template>
  <div class="container-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>容器管理</span>
          <div class="header-actions">
            <el-button type="primary" @click="handleRefresh">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </div>
      </template>
      
      <el-table
        :data="containerList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="200" />
        <el-table-column prop="name" label="名称" width="200" />
        <el-table-column prop="image" label="镜像" width="250" />
        <el-table-column prop="status" label="状态" width="120">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ports" label="端口" width="150" />
        <el-table-column prop="cpu_usage" label="CPU" width="100" />
        <el-table-column prop="memory_usage" label="内存" width="120" />
        <el-table-column label="操作" width="250" fixed="right">
          <template #default="{ row }">
            <el-button size="small" :width="70" @click="handleView(row)">详情</el-button>
            <el-button size="small" :width="70" @click="handleStart(row)">启动</el-button>
            <el-button size="small" :width="70" @click="handleStop(row)">停止</el-button>
            <el-button size="small" :width="70" @click="handleRestart(row)">重启</el-button>
            <el-button size="small" type="danger" :width="70" @click="handleRemove(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Refresh } from '@element-plus/icons-vue'
import { containerAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const containerList = ref([])
const loading = ref(false)

onMounted(() => {
  loadContainers()
})

async function loadContainers() {
  loading.value = true
  try {
    const response = await containerAPI.listContainers({ all: true })
    if (response.success) {
      containerList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载容器列表失败')
  } finally {
    loading.value = false
  }
}

function getStatusType(status) {
  const statusMap = {
    running: 'success',
    paused: 'warning',
    restarting: 'warning',
    removing: 'danger',
    exited: 'info',
    dead: 'danger'
  }
  return statusMap[status] || 'info'
}

function handleRefresh() {
  loadContainers()
}

function handleView(row) {
  ElMessageBox.prompt('请输入容器 ID', '查看详情', {
    confirmButtonText: '确定',
    cancelButtonText: '取消'
  }).then(async ({ value }) => {
    try {
      const response = await containerAPI.getContainer(value)
      if (response.success) {
        ElMessage.success('查看详情')
        // TODO: 打开详情弹窗
      }
    } catch (error) {
      ElMessage.error('查看详情失败')
    }
  })
}

function handleStart(row) {
  ElMessageBox.confirm('确定要启动容器吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await containerAPI.containerAction(row.id, 'start')
      if (response.success) {
        ElMessage.success('启动成功')
        loadContainers()
      }
    } catch (error) {
      ElMessage.error('启动失败')
    }
  })
}

function handleStop(row) {
  ElMessageBox.confirm('确定要停止容器吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await containerAPI.containerAction(row.id, 'stop')
      if (response.success) {
        ElMessage.success('停止成功')
        loadContainers()
      }
    } catch (error) {
      ElMessage.error('停止失败')
    }
  })
}

function handleRestart(row) {
  ElMessageBox.confirm('确定要重启容器吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await containerAPI.containerAction(row.id, 'restart')
      if (response.success) {
        ElMessage.success('重启成功')
        loadContainers()
      }
    } catch (error) {
      ElMessage.error('重启失败')
    }
  })
}

function handleRemove(row) {
  ElMessageBox.confirm('确定要删除容器吗？此操作不可恢复！', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await containerAPI.containerAction(row.id, 'remove')
      if (response.success) {
        ElMessage.success('删除成功')
        loadContainers()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.container-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header-actions {
  display: flex;
  gap: 10px;
}
</style>
