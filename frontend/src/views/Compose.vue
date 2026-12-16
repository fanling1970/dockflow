<template>
  <div class="compose-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>Compose 管理</span>
          <el-button type="primary" @click="handleRefresh">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </template>
      
      <el-table
        :data="composeList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="file_path" label="文件路径" width="250" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'running' ? 'success' : 'info'">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" :width="70" @click="handleStart(row)">启动</el-button>
            <el-button size="small" :width="70" @click="handleStop(row)">停止</el-button>
            <el-button size="small" :width="70" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="danger" :width="70" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Refresh } from '@element-plus/icons-vue'
import { composeAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const composeList = ref([])
const loading = ref(false)

onMounted(() => {
  loadComposes()
})

async function loadComposes() {
  loading.value = true
  try {
    const response = await composeAPI.listComposes()
    if (response.success) {
      composeList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载 Compose 列表失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadComposes()
}

function handleStart(row) {
  ElMessageBox.confirm('确定要启动 Compose 吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await composeAPI.startCompose(row.id)
      if (response.success) {
        ElMessage.success('启动成功')
        loadComposes()
      }
    } catch (error) {
      ElMessage.error('启动失败')
    }
  })
}

function handleStop(row) {
  ElMessageBox.confirm('确定要停止 Compose 吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await composeAPI.stopCompose(row.id)
      if (response.success) {
        ElMessage.success('停止成功')
        loadComposes()
      }
    } catch (error) {
      ElMessage.error('停止失败')
    }
  })
}

function handleEdit(row) {
  ElMessageBox.prompt('请输入 Compose 名称', '创建 Compose', {
    confirmButtonText: '确定',
    cancelButtonText: '取消'
  }).then(async ({ value }) => {
    try {
      const response = await composeAPI.createCompose({
        name: value,
        content: '',
        file_path: ''
      })
      if (response.success) {
        ElMessage.success('创建成功')
        loadComposes()
      }
    } catch (error) {
      ElMessage.error('创建失败')
    }
  })
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除 Compose 吗？', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await composeAPI.deleteCompose(row.id)
      if (response.success) {
        ElMessage.success('删除成功')
        loadComposes()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.compose-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
