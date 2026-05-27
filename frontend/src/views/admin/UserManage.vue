<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="filter.keyword" placeholder="用户名" clearable style="width:200px" />
      <el-select v-model="filter.status" clearable placeholder="状态" style="width:120px">
        <el-option label="启用" :value="1" />
        <el-option label="禁用" :value="0" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column label="头像" width="80">
        <template #default="{row}"><el-avatar :src="getImageUrl(row.avatar)" size="small" /></template>
      </el-table-column>
      <el-table-column prop="username" label="用户名" width="120" />
      <el-table-column prop="real_name" label="真实姓名" />
      <el-table-column prop="phone" label="手机" width="130" />
      <el-table-column prop="email" label="邮箱" />
      <el-table-column prop="gender" label="性别" width="70" />
      <el-table-column prop="campus" label="校区" width="100" />
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'danger'">{{ row.status === 1 ? '启用' : '禁用' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="注册时间" width="170" />
      <el-table-column label="操作" width="320" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDetail(row)">详情</el-button>
          <el-button size="small" type="primary" @click="openEdit(row)">编辑</el-button>
          <el-button size="small" @click="toggle(row)">{{ row.status === 1 ? '禁用' : '启用' }}</el-button>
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

    <!-- 详情弹窗 -->
    <el-dialog v-model="detailVisible" title="用户详情" width="560px">
      <div v-if="detail" class="user-detail">
        <div class="head">
          <el-avatar :src="getImageUrl(detail.avatar)" :size="72" />
          <div class="head-meta">
            <div class="name">{{ detail.real_name || detail.username }}</div>
            <div class="sub">{{ detail.username }} · {{ detail.gender || '未填写' }} · {{ detail.campus || '—' }}</div>
          </div>
        </div>
        <el-descriptions :column="2" border style="margin-top:14px">
          <el-descriptions-item label="ID">{{ detail.id }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="detail.status === 1 ? 'success' : 'danger'">{{ detail.status === 1 ? '启用' : '禁用' }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="手机">{{ detail.phone || '—' }}</el-descriptions-item>
          <el-descriptions-item label="邮箱">{{ detail.email || '—' }}</el-descriptions-item>
          <el-descriptions-item label="角色">{{ detail.role }}</el-descriptions-item>
          <el-descriptions-item label="注册时间">{{ detail.create_time }}</el-descriptions-item>
        </el-descriptions>
      </div>
      <template #footer><el-button type="primary" @click="detailVisible = false">关闭</el-button></template>
    </el-dialog>

    <!-- 编辑弹窗 -->
    <el-dialog v-model="editVisible" title="编辑用户" width="500px">
      <el-form :model="form" label-width="90px">
        <el-form-item label="用户名"><el-input :model-value="form.username" disabled /></el-form-item>
        <el-form-item label="真实姓名"><el-input v-model="form.real_name" /></el-form-item>
        <el-form-item label="手机"><el-input v-model="form.phone" /></el-form-item>
        <el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item>
        <el-form-item label="性别">
          <el-select v-model="form.gender" placeholder="请选择" style="width:100%">
            <el-option label="男" value="男" />
            <el-option label="女" value="女" />
          </el-select>
        </el-form-item>
        <el-form-item label="校区"><el-input v-model="form.campus" /></el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="form.status" :active-value="1" :inactive-value="0" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editVisible = false">取消</el-button>
        <el-button type="primary" @click="submitEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { userApi } from '@/api/user'
import { getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const filter = reactive({ keyword: '', status: '', page: 1, size: 10 })

const detailVisible = ref(false)
const detail = ref(null)
const editVisible = ref(false)
const form = reactive({ id: 0, username: '', real_name: '', phone: '', email: '', gender: '', campus: '', status: 1 })

async function load() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    const res = await userApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally { loading.value = false }
}
function search() { filter.page = 1; load() }
function reset() { filter.keyword = ''; filter.status = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
async function toggle(row) { await userApi.toggle(row.id); ElMessage.success('操作成功'); load() }
async function del(id) { await userApi.delete(id); ElMessage.success('删除成功'); load() }

async function openDetail(row) {
  const res = await userApi.detail(row.id)
  detail.value = res.data
  detailVisible.value = true
}
function openEdit(row) {
  form.id = row.id
  form.username = row.username
  form.real_name = row.real_name || ''
  form.phone = row.phone || ''
  form.email = row.email || ''
  form.gender = row.gender || ''
  form.campus = row.campus || ''
  form.status = row.status
  editVisible.value = true
}
async function submitEdit() {
  await userApi.adminUpdate(form.id, {
    real_name: form.real_name,
    phone: form.phone,
    email: form.email,
    gender: form.gender,
    campus: form.campus,
    status: form.status,
  })
  ElMessage.success('修改成功')
  editVisible.value = false
  load()
}
onMounted(load)
</script>

<style scoped>
.user-detail .head { display: flex; align-items: center; gap: 14px; }
.user-detail .name { font-size: 18px; color: var(--primary-color); font-weight: 700; letter-spacing: 1px; }
.user-detail .sub { color: var(--text-muted); font-size: 13px; margin-top: 4px; }
</style>
