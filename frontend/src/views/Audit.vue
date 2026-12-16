<template>
  <div class="audit-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>日志审计</span>
          <el-button type="primary" @click="handleRefresh">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </template>
      
      <el-form :inline="true" class="filter-form">
        <el-form-item label="操作">
          <el-select v-model="filterAction" placeholder="全部" clearable>
            <el-option label="创建" value="create" />
            <el-option label="更新" value="update" />
            <el-option label="删除" value="delete" />
            <el-option label="启动" value="start" />
            <el-option label="停止" value="stop" />
            <el-option label="重启" value="restart" />
          </el-select>
        </el-form-item>
        <el-form-item label="资源类型">
          <el-select v-model="filterResourceType" placeholder="全部" clearable>
            <el-option label="容器" value="container" />
            <el-option label="镜像" value="image" />
            <el-option label="Compose" value="compose" />
            <el-option label="网络" value="network" />
            <el-option label="卷" value="volume" />
            <el-option label="任务" value="task" />
            <el-option label="文件" value="file" />
          </el-select>
        </el-form-item>
      </el-form>
      
      <el-table
        :data="auditList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="action" label="操作" width="100" />
        <el-table-column prop="resource_type" label="资源类型" width="120" />
        <el-table-column prop="resource_id" label="资源 ID" width="150" />
        <el-table-column prop="user_name" label="用户" width="120" />
        <el-table-column prop="ip_address" label="IP 地址" width="120" />
        <el-table-column prop="details" label="详情" />
        <el-table-column prop="created_at" label="时间" width="180" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Refresh } from '@element-plus/icons-vue'
import { auditAPI } from '@/api'
import { ElMessage } from 'element-plus'

const auditList = ref([])
const loading = ref(false)
const filterAction = ref('')
const filterResourceType = ref('')

onMounted(() => {
  loadAuditLogs()
})

async function loadAuditLogs() {
  loading.value = true
  try {
    const params = {}
    if (filterAction.value) params.action = filterAction.value
    if (filterResourceType.value) params.resource_type = filterResourceType.value
    
    const response = await auditAPI.listAuditLogs(params)
    if (response.success) {
      auditList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载审计日志失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadAuditLogs()
}
</script>

<style scoped>
.audit-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.filter-form {
  margin-bottom: 20px;
}
</style>
