<template>
  <div class="card-s14">
    <div class="title-bar">我的评价</div>
    <el-tabs v-model="activeTab" @tab-change="load">
      <el-tab-pane label="我发布的" name="sent" />
      <el-tab-pane label="我收到的" name="received" />
    </el-tabs>
    <div class="table-wrap">
      <el-table :data="list" stripe v-loading="loading">
      <el-table-column prop="goods_title" label="商品" min-width="180" show-overflow-tooltip />
      <el-table-column label="评分" width="160">
        <template #default="{row}"><el-rate :model-value="row.rating" disabled /></template>
      </el-table-column>
      <el-table-column prop="content" label="评价内容" min-width="220" show-overflow-tooltip />
      <el-table-column label="回复" min-width="180" show-overflow-tooltip>
        <template #default="{row}">
          <span v-if="row.reply">{{ row.reply }}</span>
          <el-button v-else-if="activeTab === 'received'" type="primary" link @click="openReply(row)">去回复</el-button>
          <span v-else>-</span>
        </template>
      </el-table-column>
      <el-table-column prop="create_time" label="评价时间" width="170" show-overflow-tooltip />
      <el-table-column label="详情" width="90" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="detail(row)">详情</el-button>
        </template>
      </el-table-column>
      </el-table>
    </div>
    <el-dialog v-model="replyDialog" title="回复评价" width="460px">
      <el-input v-model="replyText" type="textarea" :rows="4" maxlength="300" show-word-limit />
      <template #footer>
        <el-button @click="replyDialog = false">取消</el-button>
        <el-button type="primary" @click="submitReply">提交回复</el-button>
      </template>
    </el-dialog>
    <el-dialog v-model="detailDialog" title="评价详情" width="560px">
      <el-descriptions v-if="current.id" :column="1" border>
        <el-descriptions-item label="商品">{{ current.goods_title }}</el-descriptions-item>
        <el-descriptions-item label="评分">{{ current.rating }}</el-descriptions-item>
        <el-descriptions-item label="评价人">{{ current.user_name }}</el-descriptions-item>
        <el-descriptions-item label="评价内容">{{ current.content || '-' }}</el-descriptions-item>
        <el-descriptions-item label="回复">{{ current.reply || '-' }}</el-descriptions-item>
        <el-descriptions-item label="评价时间">{{ current.create_time }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { commentApi } from '@/api/comment'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const userStore = useUserStore()
const list = ref([])
const loading = ref(false)
const activeTab = ref('sent')
const replyDialog = ref(false)
const detailDialog = ref(false)
const replyText = ref('')
const current = reactive({ id: 0, goods_title: '', user_name: '', rating: 0, content: '', reply: '', create_time: '' })
async function load() {
  loading.value = true
  try {
    const params = { size: 50 }
    if (activeTab.value === 'sent') params.user_id = userStore.userInfo.id
    else params.seller_id = userStore.userInfo.id
    const res = await commentApi.list(params)
    list.value = res.data.records || []
  } finally {
    loading.value = false
  }
}
function detail(row) {
  Object.assign(current, row)
  detailDialog.value = true
}
function openReply(row) {
  current.id = row.id
  replyText.value = ''
  replyDialog.value = true
}
async function submitReply() {
  if (!replyText.value) return ElMessage.warning('请输入回复内容')
  await commentApi.reply(current.id, replyText.value)
  ElMessage.success('回复成功')
  replyDialog.value = false
  load()
}
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.table-wrap {
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
}
</style>
