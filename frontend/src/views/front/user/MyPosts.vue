<template>
  <div class="card-s14">
    <div class="title-bar">我的帖子</div>
    <div class="table-wrap">
      <el-table :data="list" stripe v-loading="loading">
        <el-table-column prop="title" label="标题" min-width="180" show-overflow-tooltip />
        <el-table-column prop="post_type" label="类型" width="90" align="center" />
        <el-table-column prop="view_count" label="浏览" width="70" align="center" />
        <el-table-column prop="reply_count" label="回复" width="70" align="center" />
        <el-table-column prop="status" label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '已发布' : '已删除' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="发布时间" width="170" show-overflow-tooltip />
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="router.push(`/forum/${row.id}`)">查看</el-button>
            <el-button size="small" type="primary" :disabled="row.status !== 1" @click="openEdit(row)">编辑</el-button>
            <el-popconfirm title="确认删除该帖子？" @confirm="del(row.id)">
              <template #reference>
                <el-button size="small" type="danger" :disabled="row.status !== 1">删除</el-button>
              </template>
            </el-popconfirm>
          </template>
        </el-table-column>
      </el-table>
    </div>
    <el-pagination
      background layout="prev, pager, next, total"
      :total="total" :page-size="size" :current-page="page" @current-change="onPage"
      style="margin-top:16px; text-align:right; justify-content:flex-end"
    />

    <el-dialog v-model="editDialog" title="编辑帖子" width="760px" destroy-on-close>
      <el-form :model="editForm" label-width="80px">
        <el-form-item label="类型">
          <el-radio-group v-model="editForm.post_type">
            <el-radio-button label="求购" />
            <el-radio-button label="急出" />
            <el-radio-button label="交流" />
          </el-radio-group>
        </el-form-item>
        <el-form-item label="标题"><el-input v-model="editForm.title" maxlength="100" show-word-limit /></el-form-item>
        <el-form-item label="内容">
          <MediaEditor v-model="editForm.content" placeholder="请输入帖子内容，支持图文..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialog = false">取消</el-button>
        <el-button type="primary" @click="saveEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { reactive, ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { forumApi } from '@/api/forum'
import { isHtmlEmpty } from '@/utils/text'
import MediaEditor from '@/components/MediaEditor.vue'

const router = useRouter()
const list = ref([])
const total = ref(0)
const page = ref(1)
const size = ref(10)
const loading = ref(false)
const editDialog = ref(false)
const editForm = reactive({ id: 0, title: '', content: '', post_type: '交流' })

async function load() {
  loading.value = true
  try {
    const res = await forumApi.myPosts({ page: page.value, size: size.value })
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally {
    loading.value = false
  }
}

function openEdit(row) {
  editForm.id = row.id
  editForm.title = row.title || ''
  editForm.content = row.content || ''
  editForm.post_type = row.post_type || '交流'
  editDialog.value = true
}

async function saveEdit() {
  if (!editForm.title.trim() || isHtmlEmpty(editForm.content)) {
    return ElMessage.warning('请填写标题和内容')
  }
  await forumApi.updatePost(editForm.id, {
    title: editForm.title,
    content: editForm.content,
    post_type: editForm.post_type,
  })
  ElMessage.success('更新成功')
  editDialog.value = false
  load()
}

async function del(id) {
  await forumApi.deletePost(id)
  ElMessage.success('删除成功')
  load()
}

function onPage(p) { page.value = p; load() }
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.table-wrap { width: 100%; max-width: 100%; overflow-x: auto; }
</style>
