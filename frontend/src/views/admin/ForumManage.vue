<template>
  <div class="forum-manage">
    <div class="admin-table-card filter-bar">
      <el-input v-model="query.keyword" placeholder="帖子标题/内容" clearable />
      <el-select v-model="query.post_type" placeholder="类型" clearable>
        <el-option label="求购" value="求购" />
        <el-option label="急出" value="急出" />
        <el-option label="交流" value="交流" />
      </el-select>
      <el-select v-model="query.status" placeholder="状态" clearable>
        <el-option label="正常" :value="1" />
        <el-option label="下架" :value="0" />
      </el-select>
      <el-button type="primary" @click="load">查询</el-button>
    </div>
    <div class="admin-table-card">
      <el-table :data="posts" stripe v-loading="loading">
        <el-table-column prop="title" label="标题" min-width="220" show-overflow-tooltip />
        <el-table-column prop="post_type" label="类型" width="90" align="center" />
        <el-table-column prop="user_name" label="发布人" width="120" align="center" />
        <el-table-column prop="view_count" label="浏览" width="80" align="center" />
        <el-table-column prop="reply_count" label="回复" width="80" align="center" />
        <el-table-column label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '正常' : '下架' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="置顶" width="90" align="center">
          <template #default="{ row }">
            <el-switch :model-value="row.top === 1" @change="toggleTop(row)" />
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="发布时间" width="170" show-overflow-tooltip />
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="showDetail(row)">详情</el-button>
            <el-button v-if="row.status === 1" size="small" type="warning" @click="setStatus(row, 0)">下架</el-button>
            <el-button v-else size="small" type="success" @click="setStatus(row, 1)">恢复</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-pagination
        layout="total, prev, pager, next"
        :total="total"
        :page-size="query.size"
        v-model:current-page="query.page"
        @current-change="load"
      />
    </div>

    <el-dialog v-model="detailVisible" title="帖子详情" width="720px">
      <div v-if="detail.id" class="detail-box">
        <h3>{{ detail.title }}</h3>
        <p class="detail-meta">{{ detail.post_type }} · {{ detail.user_name }} · {{ detail.create_time }}</p>
        <p class="detail-content">{{ detail.content }}</p>
        <el-divider>回复管理</el-divider>
        <div v-for="reply in detail.replies" :key="reply.id" class="reply-row">
          <div>
            <div class="reply-meta">{{ reply.user_name }} · {{ reply.create_time }}</div>
            <div>{{ reply.content }}</div>
          </div>
          <el-button
            size="small"
            :type="reply.status === 1 ? 'warning' : 'success'"
            @click="setReplyStatus(reply)"
          >
            {{ reply.status === 1 ? '隐藏' : '恢复' }}
          </el-button>
        </div>
        <el-empty v-if="!detail.replies?.length" description="暂无回复" />
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { ElMessage } from 'element-plus'
import { forumApi } from '@/api/forum'

const posts = ref([])
const total = ref(0)
const loading = ref(false)
const detailVisible = ref(false)
const detail = ref({})
const query = reactive({ page: 1, size: 10, keyword: '', post_type: '', status: '' })

async function load() {
  loading.value = true
  try {
    const res = await forumApi.posts(query)
    posts.value = res.data.records || []
    total.value = res.data.total || 0
  } finally {
    loading.value = false
  }
}

async function setStatus(row, status) {
  await forumApi.updatePostStatus(row.id, status)
  ElMessage.success('状态已更新')
  load()
}

async function toggleTop(row) {
  await forumApi.updatePostTop(row.id, row.top !== 1)
  ElMessage.success('置顶状态已更新')
  load()
}

async function showDetail(row) {
  const res = await forumApi.detail(row.id)
  detail.value = res.data
  detailVisible.value = true
}

async function setReplyStatus(reply) {
  await forumApi.updateReplyStatus(reply.id, reply.status === 1 ? 0 : 1)
  ElMessage.success('回复状态已更新')
  showDetail(detail.value)
}

onMounted(load)
</script>

<style scoped>
.filter-bar { display: grid; grid-template-columns: 1fr 140px 120px 90px; gap: 12px; margin-bottom: 16px; }
.detail-box h3 { margin: 0; color: var(--primary-color); }
.detail-meta, .reply-meta { color: var(--text-muted); font-size: 12px; }
.detail-content { white-space: pre-wrap; line-height: 1.8; }
.reply-row { display: flex; justify-content: space-between; gap: 12px; padding: 12px 0; border-bottom: 1px dashed var(--border-color); }
</style>
