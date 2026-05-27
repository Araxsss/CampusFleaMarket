<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-button type="primary" @click="openCreate">新增管理员</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column label="头像" width="80">
        <template #default="{row}"><el-avatar :src="getImageUrl(row.avatar)" size="small" /></template>
      </el-table-column>
      <el-table-column prop="username" label="账号" width="150" />
      <el-table-column prop="real_name" label="姓名" />
      <el-table-column prop="last_login_time" label="最后登录" width="180" />
      <el-table-column prop="create_time" label="创建时间" width="180" />
      <el-table-column label="操作" width="220" fixed="right">
        <template #default="{row}">
          <el-button size="small" type="primary" @click="openEdit(row)">编辑</el-button>
          <el-popconfirm title="确认删除该管理员？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger" :disabled="row.username === 'admin'">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="createVisible" title="新增管理员" width="440px">
      <el-form :model="newForm" label-width="90px">
        <el-form-item label="账号"><el-input v-model="newForm.username" /></el-form-item>
        <el-form-item label="密码"><el-input v-model="newForm.password" type="password" show-password /></el-form-item>
        <el-form-item label="姓名"><el-input v-model="newForm.real_name" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="createVisible = false">取消</el-button>
        <el-button type="primary" @click="saveCreate">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="editVisible" title="编辑管理员" width="500px">
      <el-form :model="editForm" label-width="90px">
        <el-form-item label="账号"><el-input :model-value="editForm.username" disabled /></el-form-item>
        <el-form-item label="姓名"><el-input v-model="editForm.real_name" /></el-form-item>
        <el-form-item label="头像">
          <el-upload :action="uploadUrl" :show-file-list="false" name="file" :on-success="onAvatar">
            <img v-if="editForm.avatar" :src="getImageUrl(editForm.avatar)" style="width:80px;height:80px;object-fit:cover;border-radius:50%" />
            <el-button v-else>上传头像</el-button>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editVisible = false">取消</el-button>
        <el-button type="primary" @click="saveEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { userApi } from '@/api/user'
import { uploadUrl, getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const list = ref([])
const loading = ref(false)
const createVisible = ref(false)
const editVisible = ref(false)
const newForm = reactive({ username: '', password: '', real_name: '' })
const editForm = reactive({ id: 0, username: '', real_name: '', avatar: '' })

async function load() {
  loading.value = true
  try {
    const res = await userApi.adminList({ size: 100 })
    list.value = res.data.records || []
  } finally { loading.value = false }
}
function openCreate() { newForm.username = ''; newForm.password = ''; newForm.real_name = ''; createVisible.value = true }
async function saveCreate() {
  if (!newForm.username || !newForm.password) return ElMessage.warning('请填写完整')
  await userApi.adminCreate(newForm)
  ElMessage.success('新增成功')
  createVisible.value = false
  load()
}
function openEdit(row) {
  editForm.id = row.id
  editForm.username = row.username
  editForm.real_name = row.real_name || ''
  editForm.avatar = row.avatar || ''
  editVisible.value = true
}
function onAvatar(res) { if (res.code === 200) editForm.avatar = res.data }
async function saveEdit() {
  await userApi.adminUpdateAdmin(editForm.id, { real_name: editForm.real_name, avatar: editForm.avatar })
  ElMessage.success('修改成功')
  editVisible.value = false
  load()
}
async function del(id) { await userApi.adminDelete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>
