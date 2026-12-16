import request from './request'

// 容器 API

// 导出 request
export { request }
export const containerAPI = {
  // 获取容器列表
  listContainers(params) {
    return request.get('/container/list', { params })
  },
  
  // 获取容器详情
  getContainer(containerId) {
    return request.get(`/container/${containerId}`)
  },
  
  // 执行容器操作
  containerAction(containerId, action) {
    return request.post(`/container/${containerId}/action`, { action })
  },
  
  // 获取容器日志
  containerLogs(containerId, params) {
    return request.get(`/container/${containerId}/logs`, { params })
  },
  
  // 获取容器统计
  containerStats(containerId) {
    return request.get(`/container/${containerId}/stats`)
  }
}

// Compose API
export const composeAPI = {
  // 获取 Compose 列表
  listComposes() {
    return request.get('/compose/list')
  },
  
  // 创建 Compose
  createCompose(data) {
    return request.post('/compose/create', data)
  },
  
  // 获取 Compose 详情
  getCompose(composeId) {
    return request.get(`/compose/${composeId}`)
  },
  
  // 启动 Compose
  startCompose(composeId) {
    return request.post(`/compose/${composeId}/start`)
  },
  
  // 停止 Compose
  stopCompose(composeId) {
    return request.post(`/compose/${composeId}/stop`)
  },
  
  // 删除 Compose
  deleteCompose(composeId) {
    return request.delete(`/compose/${composeId}`)
  }
}

// 镜像 API
export const imageAPI = {
  // 获取镜像列表
  listImages(params) {
    return request.get('/image/list', { params })
  },
  
  // 拉取镜像
  pullImage(imageName) {
    return request.post('/image/pull', { image_name: imageName })
  },
  
  // 删除镜像
  deleteImage(imageId) {
    return request.delete(`/image/delete/${imageId}`)
  }
}

// 网络 API
export const networkAPI = {
  // 获取网络列表
  listNetworks() {
    return request.get('/network/list')
  },
  
  // 创建网络
  createNetwork(data) {
    return request.post('/network/create', data)
  },
  
  // 删除网络
  deleteNetwork(networkId) {
    return request.delete(`/network/delete/${networkId}`)
  }
}

// 卷 API
export const volumeAPI = {
  // 获取卷列表
  listVolumes() {
    return request.get('/volume/list')
  },
  
  // 创建卷
  createVolume(data) {
    return request.post('/volume/create', data)
  },
  
  // 删除卷
  deleteVolume(volumeId) {
    return request.delete(`/volume/delete/${volumeId}`)
  }
}

// 计划任务 API
export const taskAPI = {
  // 获取任务列表
  listTasks() {
    return request.get('/task/list')
  },
  
  // 创建任务
  createTask(data) {
    return request.post('/task/create', data)
  },
  
  // 更新任务
  updateTask(taskId, data) {
    return request.put(`/task/${taskId}`, data)
  },
  
  // 删除任务
  deleteTask(taskId) {
    return request.delete(`/task/${taskId}`)
  },
  
  // 执行任务
  runTask(taskId) {
    return request.post(`/task/${taskId}/run`)
  }
}

// 审计日志 API
export const auditAPI = {
  // 获取审计日志列表
  listAuditLogs(params) {
    return request.get('/audit/list', { params })
  },
  
  // 导出审计日志
  exportAuditLogs() {
    return request.get('/audit/export')
  }
}

// 文件 API
export const fileAPI = {
  // 获取远程目录列表
  listRemoteDir(path) {
    return request.get('/file/list', { params: { path } })
  },
  
  // 上传文件
  uploadFile(data) {
    return request.post('/file/upload', data, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
  },
  
  // 下载文件
  downloadFile(path) {
    return request.get(`/file/download/${path}`, {
      responseType: 'blob'
    })
  },
  
  // 删除远程文件
  deleteRemoteFile(path) {
    return request.delete(`/file/delete/${path}`)
  }
}

// 登录 API
export const authAPI = {
  // 登录
  login(data) {
    return request.post('/auth/login', data)
  },
  
  // 登出
  logout() {
    return request.post('/auth/logout')
  },
  
  // 获取当前用户
  getCurrentUser() {
    return request.get('/auth/current')
  }
}
