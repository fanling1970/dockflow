<template>
  <div class="file-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>宿主机文件管理</span>
          <div class="header-actions">
            <el-button type="primary" @click="handleRefresh">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </div>
      </template>
      
      <el-form :inline="true" class="filter-form">
        <el-form-item label="路径">
          <el-input v-model="currentPath" placeholder="输入路径后按回车" @keyup.enter="loadDir" />
        </el-form-item>
      </el-form>
      
      <el-table
        :data="fileList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="name" label="名称" width="250" />
        <el-table-column prop="size" label="大小" width="120" />
        <el-table-column prop="type" label="类型" width="80" />
        <el-table-column prop="modified" label="修改时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" :width="70" @click="handleView(row)">查看</el-button>
            <el-button size="small" :width="70" @click="handleDownload(row)">下载</el-button>
            <el-button size="small" :width="70" @click="handleUpload(row)">上传</el-button>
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
import { fileAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const fileList = ref([])
const loading = ref(false)
const currentPath = ref('/')

onMounted(() => {
  loadDir()
})

async function loadDir() {
  loading.value = true
  try {
    const response = await fileAPI.listRemoteDir(currentPath.value)
    if (response.success) {
      fileList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载目录失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadDir()
}

function handleView(row) {
  ElMessage.success('查看功能待实现')
}

function handleDownload(row) {
  ElMessage.success('下载功能待实现')
}

function handleUpload(row) {
  ElMessage.success('上传功能待实现')
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除文件吗？', '警告', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await fileAPI.deleteRemoteFile(row.path)
      if (response.success) {
        ElMessage.success('删除成功')
        loadDir()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.file-page {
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

.filter-form {
  margin-bottom: 20px;
}
</style>
