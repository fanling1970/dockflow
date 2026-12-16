<template>
  <div class="ssh-console-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>SSH 控制台</span>
          <div class="header-actions">
            <el-button :type="connected ? 'success' : 'primary'" @click="handleConnect">
              {{ connected ? '已连接' : '连接' }}
            </el-button>
            <el-button @click="handleDisconnect" :disabled="!connected">
              断开
            </el-button>
          </div>
        </div>
      </template>
      
      <div v-if="connected" class="terminal-container">
        <div ref="terminalRef" class="terminal"></div>
      </div>
      
      <div v-else class="not-connected">
        <el-alert title="请点击上方连接按钮建立 SSH 连接" type="info" :closable="false" />
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { Terminal, FitAddon } from 'xterm'
import { FitAddon as FitAddonImport } from 'xterm-addon-fit'
import 'xterm/css/xterm.css'
import { ssh_service } from '@/services/ssh_service'
import { ElMessage } from 'element-plus'

const terminalRef = ref(null)
const connected = ref(false)
let terminal = null
let fitAddon = null

onMounted(() => {
  initTerminal()
})

function initTerminal() {
  terminal = new Terminal({
    cursorBlink: true,
    fontSize: 14,
    fontFamily: 'Menlo, Monaco, "Courier New", monospace',
    theme: {
      background: '#1e1e1e'
    }
  })
  
  fitAddon = new FitAddonImport()
  terminal.loadAddon(fitAddon)
  
  if (terminalRef.value) {
    terminal.open(terminalRef.value)
    fitAddon.fit()
  }
}

async function handleConnect() {
  try {
    const response = await ssh_service.connect()
    if (response.success) {
      connected.value = true
      ElMessage.success('连接成功')
      
      // 自动执行 docker info 命令
      executeCommand('docker info')
    }
  } catch (error) {
    ElMessage.error('连接失败')
  }
}

async function handleDisconnect() {
  try {
    await ssh_service.disconnect()
    connected.value = false
    ElMessage.success('已断开连接')
  } catch (error) {
    ElMessage.error('断开失败')
  }
}

function executeCommand(command) {
  if (terminal) {
    terminal.write(command + '\n')
  }
}
</script>

<style scoped>
.ssh-console-page {
  padding: 20px;
  height: calc(100vh - 120px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.terminal-container {
  height: calc(100vh - 200px);
  border: 1px solid #333;
  border-radius: 4px;
}

.terminal {
  height: 100%;
  width: 100%;
}

.not-connected {
  display: flex;
  justify-content: center;
  align-items: center;
  height: 400px;
}
</style>
