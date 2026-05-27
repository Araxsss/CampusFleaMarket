<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="filter.keyword" placeholder="标题" clearable style="width:200px" />
      <el-select v-model="filter.status" clearable placeholder="状态" style="width:140px">
        <el-option label="待处理" :value="0" />
        <el-option label="已回复" :value="1" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="user_name" label="用户" width="120" />
      <el-table-column prop="type" label="类型" width="90" />
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="content" label="内容" show-overflow-tooltip />
      <el-table-column prop="reply" label="回复" show-overflow-tooltip />
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'warning'">{{ row.status === 1 ? '已回复' : '待处理' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="时间" width="170" />
      <el-table-column label="操作" width="240" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDetail(row)">详情</el-button>
          <el-button size="small" type="primary" @click="openReply(row)">回复</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination
      background layout="prev, pager, next, total"
      :total="total" :page-size="filter.size" :current-page="filter.page"
      @current-change="onPage"
      style="margin-top:16px; justify-content:flex-end"
    />
    <el-dialog v-model="replyDialog" title="反馈回复" width="460px">
      <el-input v-model="replyText" type="textarea" :rows="4" />
      <template #footer>
        <el-button @click="replyDialog = false">取消</el-button>
        <el-button type="primary" @click="submit">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="反馈详情" width="540px">
      <div v-if="detail">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="ID">{{ detail.id }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="detail.status === 1 ? 'success' : 'warning'">{{ detail.status === 1 ? '已回复' : '待处理' }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="用户">{{ detail.user_name }}</el-descriptions-item>
          <el-descriptions-item label="类型">{{ detail.type }}</el-descriptions-item>
          <el-descriptions-item label="标题" :span="2">{{ detail.title }}</el-descriptions-item>
          <el-descriptions-item label="反馈内容" :span="2">
            <div style="white-space:pre-wrap;line-height:1.6">{{ detail.content }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="管理员回复" :span="2">
            <div style="white-space:pre-wrap;line-height:1.6;color:#9A4A58">{{ detail.reply || '—' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="提交时间" :span="2">{{ detail.create_time }}</el-descriptions-item>
        </el-descriptions>
      </div>
      <template #footer><el-button type="primary" @click="detailVisible = false">关闭</el-button></template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { feedbackApi } from '@/api/feedback'
import { ElMessage } from 'element-plus'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const filter = reactive({ keyword: '', status: '', page: 1, size: 10 })
const replyDialog = ref(false)
const replyText = ref('')
const currentId = ref(0)
const detailVisible = ref(false)
const detail = ref(null)
function openDetail(row) { detail.value = row; detailVisible.value = true }

async function load() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    const res = await feedbackApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally { loading.value = false }
}
function search() { filter.page = 1; load() }
function reset() { filter.keyword = ''; filter.status = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
function openReply(row) { currentId.value = row.id; replyText.value = row.reply || ''; replyDialog.value = true }
async function submit() {
  await feedbackApi.reply(currentId.value, replyText.value)
  ElMessage.success('回复成功')
  replyDialog.value = false
  load()
}
async function del(id) { await feedbackApi.delete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>
