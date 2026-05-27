<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="keyword" placeholder="公告标题" clearable style="width:200px" />
      <el-button type="primary" @click="load">查询</el-button>
      <el-button type="primary" @click="openDialog()">发布公告</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="title" label="标题" />
      <el-table-column label="置顶" width="90">
        <template #default="{row}"><el-tag v-if="row.top === 1" type="warning">置顶</el-tag></template>
      </el-table-column>
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '已发布' : '下线' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="发布时间" width="180" />
      <el-table-column label="操作" width="260" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDetail(row)">详情</el-button>
          <el-button size="small" type="primary" @click="openDialog(row)">编辑</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialog" :title="form.id ? '编辑公告' : '发布公告'" width="860px" @closed="cleanEditor">
      <el-form :model="form" label-width="80px">
        <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="内容">
          <div style="border:1px solid #DCDFE6; border-radius:6px; width:100%">
            <Toolbar
              style="border-bottom:1px solid #E4E7ED"
              :editor="editorRef"
              :default-config="toolbarConfig"
              :mode="mode"
            />
            <Editor
              v-model="form.content"
              :default-config="editorConfig"
              :mode="mode"
              style="height: 380px; overflow-y: hidden"
              @on-created="onCreated"
            />
          </div>
        </el-form-item>
        <el-form-item label="置顶"><el-switch v-model="form.top" :active-value="1" :inactive-value="0" /></el-form-item>
        <el-form-item label="状态"><el-switch v-model="form.status" :active-value="1" :inactive-value="0" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="公告详情" width="780px">
      <div v-if="detail">
        <h2 class="d-title">{{ detail.title }}</h2>
        <div class="d-meta">
          <el-tag v-if="detail.top === 1" type="warning" size="small">置顶</el-tag>
          <el-tag :type="detail.status === 1 ? 'success' : 'info'" size="small">{{ detail.status === 1 ? '已发布' : '下线' }}</el-tag>
          <span class="time">发布时间：{{ detail.create_time }}</span>
        </div>
        <div class="d-content" v-html="detail.content"></div>
      </div>
      <template #footer><el-button type="primary" @click="detailVisible = false">关闭</el-button></template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, shallowRef, onBeforeUnmount } from 'vue'
import { noticeApi } from '@/api/notice'
import { ElMessage } from 'element-plus'
import '@wangeditor/editor/dist/css/style.css'
import { Editor, Toolbar } from '@wangeditor/editor-for-vue'

const list = ref([])
const loading = ref(false)
const keyword = ref('')
const dialog = ref(false)
const form = reactive({ id: 0, title: '', content: '', top: 0, status: 1 })
const detailVisible = ref(false)
const detail = ref(null)

const editorRef = shallowRef()
const mode = 'default'
const toolbarConfig = {}
const editorConfig = { placeholder: '请输入公告内容...', MENU_CONF: {} }
function onCreated(editor) { editorRef.value = editor }
function cleanEditor() {
  const e = editorRef.value
  if (e) e.destroy()
  editorRef.value = null
}
onBeforeUnmount(() => {
  const e = editorRef.value
  if (e) e.destroy()
})

async function load() {
  loading.value = true
  try {
    const res = await noticeApi.list({ keyword: keyword.value })
    list.value = res.data || []
  } finally { loading.value = false }
}
function openDialog(row) {
  if (row) Object.assign(form, row)
  else { form.id = 0; form.title = ''; form.content = ''; form.top = 0; form.status = 1 }
  dialog.value = true
}
function openDetail(row) { detail.value = row; detailVisible.value = true }
async function save() {
  if (!form.title || !form.content) return ElMessage.warning('请填写完整')
  if (form.id) await noticeApi.update(form.id, form)
  else await noticeApi.create(form)
  ElMessage.success('保存成功')
  dialog.value = false
  load()
}
async function del(id) { await noticeApi.delete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>

<style scoped>
.d-title { color: var(--primary-color); margin: 0 0 10px; }
.d-meta { display: flex; gap: 10px; align-items: center; padding-bottom: 10px; border-bottom: 1px solid var(--border-color); margin-bottom: 14px; }
.d-meta .time { color: var(--text-muted); font-size: 13px; }
.d-content { line-height: 1.8; }
.d-content :deep(img) { max-width: 100%; height: auto; }
</style>
