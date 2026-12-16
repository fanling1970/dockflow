<template>
  <div class="task-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>计划任务</span>
          <el-button type="primary" @click="handleRefresh">
            <el-icon><Refresh /></el-icon>
            刷新
          </el-button>
        </div>
      </template>
      
      <el-table
        :data="taskList"
        v-loading="loading"
        style="width: 100%"
        border
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="cron_expression" label="Cron 表达式" width="200" />
        <el-table-column prop="command" label="命令" width="250" />
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="enabled" label="启用" width="100">
          <template #default="{ row }">
            <el-tag :type="row.enabled ? 'success' : 'info'">
              {{ row.enabled ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="last_run_at" label="上次执行时间" width="180" />
        <el-table-column prop="next_run_at" label="下次执行时间" width="180" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" :width="90" @click="handleRun(row)">手动执行</el-button>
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
import { taskAPI } from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const taskList = ref([])
const loading = ref(false)

onMounted(() => {
  loadTasks()
})

async function loadTasks() {
  loading.value = true
  try {
    const response = await taskAPI.listTasks()
    if (response.success) {
      taskList.value = response.data
    }
  } catch (error) {
    ElMessage.error('加载任务列表失败')
  } finally {
    loading.value = false
  }
}

function handleRefresh() {
  loadTasks()
}

function handleRun(row) {
  ElMessageBox.confirm('确定要手动执行任务吗？', '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      const response = await taskAPI.runTask(row.id)
      if (response.success) {
        ElMessage.success('执行成功')
        loadTasks()
      }
    } catch (error) {
      ElMessage.error('执行失败')
    }
  })
}

function handleEdit(row) {
  ElMessageBox.prompt('请输入任务描述', '编辑任务', {
    confirmButtonText: '确定',
    cancelButtonText: '取消'
  }).then(async ({ value }) => {
    try {
      const response = await taskAPI.updateTask(row.id, {
        description: value
      })
      if (response.success) {
        ElMessage.success('编辑成功')
        loadTasks()
      }
    } catch (error) {
      ElMessage.error('编辑失败')
    }
  })
}

function handleDelete(row) {
  ElMessageBox.confirm('确定要删除任务吗？', '警告', {
    type: 'error'
  }).then(async () => {
    try {
      const response = await taskAPI.deleteTask(row.id)
      if (response.success) {
        ElMessage.success('删除成功')
        loadTasks()
      }
    } catch (error) {
      ElMessage.error('删除失败')
    }
  })
}
</script>

<style scoped>
.task-page {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
