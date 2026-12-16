<template>
  <div class="network-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>网络管理</span>
          <el-button type="primary" @click="handleRefresh">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </template>
      
      <el-table
        :data="networkList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="200" />
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="driver" label="驱动" width="120" />
        <el-table-column prop="scope" label="作用域" width="100" />
        <el-table-column prop="internal" label="内部" width="80">
          <template #default="{ row }">
            <el-tag :type="row.internal ? 'success' : 'info'">
              {{ row.internal ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="ipam_driver" label="IPAM 驱动" width="120" />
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
import { networkAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const networkList = ref([])
const loading = ref(false)

onMounted(() => {
  loadNetworks()
})

async function loadNetworks() {
  loading.value = true
  try {
    const response = await networkAPI.listNetworks()
    if (response.success) {
      networkList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载网络列表失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadNetworks()
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除网络吗？此操作可能导致正在使用该网络的容器无法访问！', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await networkAPI.deleteNetwork(row.id)
      if (response.success) {
        ElMessage.success('删除成功')
        loadNetworks()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.network-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
