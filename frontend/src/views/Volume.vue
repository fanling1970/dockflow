<template>
  <div class="volume-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>存储卷管理</span>
          <el-button type="primary" @click="handleRefresh">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </template>
      
      <el-table
        :data="volumeList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="200" />
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="driver" label="驱动" width="120" />
        <el-table-column prop="scope" label="作用域" width="100" />
        <el-table-column prop="mountpoint" label="挂载点" width="250" />
        <el-table-column prop="labels" label="标签" width="150" />
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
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
import { volumeAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const volumeList = ref([])
const loading = ref(false)

onMounted(() => {
  loadVolumes()
})

async function loadVolumes() {
  loading.value = true
  try {
    const response = await volumeAPI.listVolumes()
    if (response.success) {
      volumeList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载卷列表失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadVolumes()
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除存储卷吗？此操作可能导致数据丢失！', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await volumeAPI.deleteVolume(row.id)
      if (response.success) {
        ElMessage.success('删除成功')
        loadVolumes()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.volume-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
