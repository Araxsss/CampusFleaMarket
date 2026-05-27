<template>
  <div class="chat-card card-s14">
    <div class="title-bar">交易沟通</div>
    <div class="chat-layout">
      <aside class="conversation-list">
        <div
          v-for="item in conversations"
          :key="item.id"
          class="conversation-item"
          :class="{ active: item.id === activeId }"
          @click="selectConversation(item)"
        >
          <el-image :src="getImageUrl(item.goods_cover)" class="goods-cover" fit="cover" />
          <div class="conversation-info">
            <div class="line">
              <span class="peer">{{ item.peer_name }}</span>
              <el-badge v-if="item.unread_count" :value="item.unread_count" />
            </div>
            <div class="goods-title">{{ item.goods_title }}</div>
            <div class="last">{{ item.last_message || '暂无消息' }}</div>
          </div>
        </div>
        <el-empty v-if="!conversations.length" description="暂无沟通记录" />
      </aside>

      <main class="message-panel" v-if="activeId">
        <div class="message-head">
          <div>
            <div class="head-title">{{ activeConversation?.goods_title }}</div>
            <div class="head-sub">正在与 {{ activeConversation?.peer_name }} 沟通</div>
          </div>
          <el-tag :type="socketReady ? 'success' : 'info'">{{ socketReady ? '实时在线' : '普通发送' }}</el-tag>
        </div>
        <div ref="messageBodyRef" class="message-body">
          <div
            v-for="msg in messages"
            :key="msg.id"
            class="message-row"
            :class="{ mine: Number(msg.sender_id) === Number(userStore.userInfo?.id) }"
          >
            <el-avatar :src="getImageUrl(msg.sender_avatar)" :size="32" />
            <div class="bubble">
              <div class="content">{{ msg.content }}</div>
              <div class="time">{{ formatTime(msg.create_time) }}</div>
            </div>
          </div>
        </div>
        <div class="send-bar">
          <el-input
            v-model="input"
            type="textarea"
            :rows="2"
            maxlength="500"
            show-word-limit
            placeholder="输入消息..."
            @keydown.enter.exact.prevent="send"
          />
          <el-button type="primary" @click="send">发送</el-button>
        </div>
      </main>
      <main v-else class="message-panel empty-panel">
        <el-empty description="请选择会话" />
      </main>
    </div>
  </div>
</template>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { chatApi } from '@/api/chat'
import { getImageUrl } from '@/utils/image'
import { useUserStore } from '@/store/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const conversations = ref([])
const messages = ref([])
const activeId = ref(0)
const input = ref('')
const socketReady = ref(false)
const messageBodyRef = ref()
let socket = null

const activeConversation = computed(() => conversations.value.find(item => item.id === activeId.value))

function formatTime(value) {
  if (!value) return ''
  const text = String(value)
  if (text.includes('T')) return text.replace('T', ' ').slice(0, 19)
  return text
}

function appendMessage(msg) {
  if (!msg?.id) return
  if (!messages.value.some(item => item.id === msg.id)) {
    messages.value.push(msg)
  }
  const convId = msg.conversation_id ?? activeId.value
  const conv = conversations.value.find(item => item.id === convId)
  if (conv) {
    conv.last_message = msg.content
    conv.last_time = msg.create_time
  }
}

async function loadConversations() {
  const res = await chatApi.conversations({ size: 100 })
  conversations.value = res.data.records || []
  const routeId = Number(route.query.conversation || 0)
  const first = conversations.value.find(item => item.id === routeId) || conversations.value[0]
  if (first) await selectConversation(first)
}

async function selectConversation(item) {
  activeId.value = item.id
  router.replace({ path: '/user/chat', query: { conversation: item.id } })
  await loadMessages()
  openSocket(item.id)
  await chatApi.read(item.id)
  item.unread_count = 0
}

async function loadMessages() {
  const res = await chatApi.messages(activeId.value)
  messages.value = Array.isArray(res.data) ? res.data : []
  await scrollBottom()
}

function openSocket(id) {
  closeSocket()
  const token = localStorage.getItem('token')
  if (!token) return
  const protocol = location.protocol === 'https:' ? 'wss' : 'ws'
  socket = new WebSocket(`${protocol}://${location.host}/ws/chat/${id}/?token=${encodeURIComponent(token)}`)
  socket.onopen = () => { socketReady.value = true }
  socket.onclose = () => { socketReady.value = false }
  socket.onerror = () => { socketReady.value = false }
  socket.onmessage = async event => {
    try {
      const payload = JSON.parse(event.data)
      if (payload.type === 'message' && payload.data) {
        appendMessage(payload.data)
        await scrollBottom()
      }
    } catch (_) {}
  }
}

function closeSocket() {
  socketReady.value = false
  if (socket) socket.close()
  socket = null
}

async function send() {
  const content = input.value.trim()
  if (!content || !activeId.value) return ElMessage.warning('请输入消息内容')
  input.value = ''
  try {
    const res = await chatApi.sendMessage(activeId.value, { content })
    appendMessage(res.data)
    await scrollBottom()
  } catch (_) {
    input.value = content
  }
}

async function scrollBottom() {
  await nextTick()
  if (messageBodyRef.value) messageBodyRef.value.scrollTop = messageBodyRef.value.scrollHeight
}

onMounted(loadConversations)
onBeforeUnmount(closeSocket)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.chat-layout { display: grid; grid-template-columns: 280px 1fr; min-height: 620px; border: 1px solid var(--border-color); }
.conversation-list { border-right: 1px solid var(--border-color); background: #fafafa; overflow-y: auto; }
.conversation-item { display: flex; gap: 10px; padding: 14px; cursor: pointer; border-bottom: 1px solid var(--border-color); }
.conversation-item.active { background: var(--primary-light); border-left: 3px solid var(--accent-color); }
.goods-cover { width: 48px; height: 48px; border-radius: 6px; flex-shrink: 0; }
.conversation-info { min-width: 0; flex: 1; }
.line { display: flex; justify-content: space-between; align-items: center; }
.peer { font-weight: 700; color: var(--text-primary); }
.goods-title, .last { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: 12px; }
.goods-title { color: var(--primary-color); margin-top: 4px; }
.last { color: var(--text-muted); margin-top: 4px; }
.message-panel { display: flex; flex-direction: column; min-width: 0; }
.empty-panel { align-items: center; justify-content: center; }
.message-head { display: flex; align-items: center; justify-content: space-between; padding: 16px 18px; border-bottom: 1px solid var(--border-color); }
.head-title { font-weight: 700; color: var(--text-primary); }
.head-sub { font-size: 12px; color: var(--text-muted); margin-top: 4px; }
.message-body { flex: 1; padding: 18px; overflow-y: auto; background: #f4f6fb; }
.message-row { display: flex; gap: 10px; margin-bottom: 16px; }
.message-row.mine { flex-direction: row-reverse; }
.bubble { max-width: 68%; }
.content { background: #fff; padding: 10px 12px; border-radius: 10px; color: var(--text-primary); line-height: 1.6; box-shadow: var(--shadow-card); }
.mine .content { background: var(--primary-color); color: #fff; }
.time { font-size: 11px; color: var(--text-muted); margin-top: 4px; }
.mine .time { text-align: right; }
.send-bar { display: grid; grid-template-columns: 1fr 90px; gap: 10px; padding: 14px; border-top: 1px solid var(--border-color); }
</style>

