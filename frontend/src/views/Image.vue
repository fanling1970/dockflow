<template>
  <div class="image-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>镜像管理</span>
          <div class="header-actions">
            <el-button type="primary" @click="handleRefresh">
              <el-icon><Refresh /></el-icon>
              刷新
            </el-button>
          </div>
        </div>
      </template>
      
      <el-table
        :data="imageList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="200" />
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="tag" label="标签" width="100" />
        <el-table-column prop="size_human" label="大小" width="120" />
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" :width="70" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-card style="margin-top: 20px;">
      <template #header>
        <span>拉取镜像</span>
      </template>
      
      <el-form :inline="true" :model="pullForm">
        <el-form-item label="镜像名称">
          <el-input v-model="pullForm.imageName" placeholder="例如：nginx:latest" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handlePull">拉取</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Refresh } from '@element-plus/icons-vue'
import { imageAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const imageList = ref([])
const loading = ref(false)
const pullForm = reactive({
  imageName: ''
})

onMounted(() => {
  loadImages()
})

async function loadImages() {
  loading.value = true
  try {
    const response = await imageAPI.listImages({ all: true })
    if (response.success) {
      imageList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载镜像列表失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadImages()
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除镜像吗？此操作不可恢复！', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await imageAPI.deleteImage(row.id)
      if (response.success) {
        ElMessage.success('删除成功')
        loadImages()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}

function handlePull() {
  if (!pullForm.imageName) {
    ElMessage.warning('请输入镜像名称')
    return
  }
  
  ElMessageBox.confirm(`确定要拉取镜像 ${pullForm.imageName} 吗？`, '提示', {
    type: 'info'
  }).then(async () => {
    try {
      const response = await imageAPI.pullImage(pullForm.imageName)
      if (response.success) {
        ElMessage.success('拉取成功')
        loadImages()
      } else {
        ElMessage.error(response.data.error || '拉取失败')
      }
    } catch (error) {
      ElMessage.error('拉取失败')
    }
  })
}
</script>

<style scoped>
.image-page {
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
