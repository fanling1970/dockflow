import { request } from '@/api'

export const ssh_service = {
  connected: false,
  socket: null,

  async connect() {
    try {
      // 获取 SSH 配置
      const response = await request.get('/settings')
      if (!response.success) {
        throw new Error('获取 SSH 配置失败')
      }

      const config = response.data.ui_settings
      if (!config || !config.ssh_settings) {
        throw new Error('SSH 配置不存在')
      }

      const sshConfig = config.ssh_settings
      const { host, port, username, password } = sshConfig

      // 保存连接状态
      this.connected = true
      this.socket = null

      // 使用 WebSocket 连接（假设后端提供 WebSocket SSH 隧道）
      // 这里简化处理，实际应根据后端 API 实现
      console.log(`连接到 ${username}@${host}:${port}`)

      return {
        success: true,
        data: {
          host,
          port,
          username
        }
      }
    } catch (error) {
      console.error('SSH 连接失败:', error)
      this.connected = false
      return {
        success: false,
        error: error.message || '连接失败'
      }
    }
  },

  async disconnect() {
    try {
      this.connected = false
      if (this.socket) {
        this.socket.close()
        this.socket = null
      }
      console.log('SSH 连接已断开')
      return { success: true }
    } catch (error) {
      console.error('断开 SSH 连接失败:', error)
      return {
        success: false,
        error: error.message || '断开失败'
      }
    }
  },

  async executeCommand(command) {
    if (!this.connected || !this.socket) {
      return {
        success: false,
        error: '未连接到 SSH'
      }
    }

    try {
      // 发送命令到后端
      const response = await request.post('/ssh/execute', { command })
      
      if (response.success) {
        return {
          success: true,
          data: response.data.output || ''
        }
      } else {
        return {
          success: false,
          error: response.data.error || '命令执行失败'
        }
      }
    } catch (error) {
      console.error('执行命令失败:', error)
      return {
        success: false,
        error: error.message || '执行失败'
      }
    }
  }
}
