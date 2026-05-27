<template>
  <div class="card-s14">
    <div class="title-bar">意见反馈</div>
    <el-form :model="form" label-width="80px" style="max-width:640px">
      <el-form-item label="类型">
        <el-radio-group v-model="form.type">
          <el-radio value="建议">建议</el-radio>
          <el-radio value="投诉">投诉</el-radio>
          <el-radio value="咨询">咨询</el-radio>
          <el-radio value="其他">其他</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item label="标题"><el-input v-model="form.title" maxlength="100" show-word-limit /></el-form-item>
      <el-form-item label="内容"><el-input v-model="form.content" type="textarea" :rows="5" maxlength="500" show-word-limit /></el-form-item>
      <el-form-item><el-button type="primary" @click="submit">提交反馈</el-button></el-form-item>
    </el-form>

    <div class="title-bar" style="margin-top:30px">历史反馈</div>
    <el-table :data="list" stripe>
      <el-table-column prop="type" label="类型" width="80" show-overflow-tooltip />
      <el-table-column prop="title" label="标题" min-width="160" show-overflow-tooltip />
      <el-table-column prop="content" label="内容" min-width="220" show-overflow-tooltip />
      <el-table-column prop="reply" label="回复" min-width="180" show-overflow-tooltip />
      <el-table-column label="状态" width="90">
        <template #default="{row}">
          <el-tag v-if="row.status === 1" type="success">已回复</el-tag>
          <el-tag v-else type="warning">待处理</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="create_time" label="时间" width="170" show-overflow-tooltip />
      <el-table-column label="操作" width="140" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="showDetail(row)">详情</el-button>
          <el-popconfirm title="确认删除该反馈？" @confirm="remove(row)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="detailDialog" title="反馈详情" width="560px">
      <el-descriptions v-if="current.id" :column="1" border>
        <el-descriptions-item label="类型">{{ current.type }}</el-descriptions-item>
        <el-descriptions-item label="标题">{{ current.title }}</el-descriptions-item>
        <el-descriptions-item label="反馈内容">{{ current.content }}</el-descriptions-item>
        <el-descriptions-item label="处理状态">{{ current.status === 1 ? '已回复' : '待处理' }}</el-descriptions-item>
        <el-descriptions-item label="回复内容">{{ current.reply || '-' }}</el-descriptions-item>
        <el-descriptions-item label="提交时间">{{ current.create_time }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { feedbackApi } from '@/api/feedback'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const userStore = useUserStore()
const form = reactive({ type: '建议', title: '', content: '' })
const list = ref([])
const detailDialog = ref(false)
const current = reactive({ id: 0, type: '', title: '', content: '', reply: '', status: 0, create_time: '' })
async function load() {
  const res = await feedbackApi.list({ user_id: userStore.userInfo.id, size: 30 })
  list.value = res.data.records || []
}
async function submit() {
  if (!form.title || !form.content) return ElMessage.warning('请填写标题和内容')
  await feedbackApi.create({ ...form, user_id: userStore.userInfo.id })
  ElMessage.success('提交成功')
  form.title = ''
  form.content = ''
  load()
}
function showDetail(row) {
  Object.assign(current, row)
  detailDialog.value = true
}
async function remove(row) {
  await feedbackApi.delete(row.id)
  ElMessage.success('删除成功')
  load()
}
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
</style>
