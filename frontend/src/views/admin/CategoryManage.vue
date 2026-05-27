<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="keyword" placeholder="分类名称" clearable style="width:200px" />
      <el-button type="primary" @click="load">查询</el-button>
      <el-button type="primary" @click="openDialog()"><el-icon><Plus /></el-icon>新增分类</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="name" label="分类名称" />
      <el-table-column prop="sort" label="排序" width="100" />
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '启用' : '禁用' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="创建时间" width="170" />
      <el-table-column label="操作" width="180" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialog" :title="form.id ? '编辑分类' : '新增分类'" width="480px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sort" :min="0" /></el-form-item>
        <el-form-item label="状态">
          <el-switch v-model="form.status" :active-value="1" :inactive-value="0" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog = false">取消</el-button>
        <el-button type="primary" @click="submit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { categoryApi } from '@/api/category'
import { ElMessage } from 'element-plus'

const list = ref([])
const loading = ref(false)
const keyword = ref('')
const dialog = ref(false)
const form = reactive({ id: 0, name: '', sort: 0, status: 1 })

async function load() {
  loading.value = true
  try {
    const res = await categoryApi.list({ keyword: keyword.value })
    list.value = res.data || []
  } finally { loading.value = false }
}
function openDialog(row) {
  if (row) Object.assign(form, row)
  else { form.id = 0; form.name = ''; form.sort = 0; form.status = 1 }
  dialog.value = true
}
async function submit() {
  if (!form.name) return ElMessage.warning('名称必填')
  if (form.id) await categoryApi.update(form.id, form)
  else await categoryApi.create(form)
  ElMessage.success('保存成功')
  dialog.value = false
  load()
}
async function del(id) {
  await categoryApi.delete(id)
  ElMessage.success('删除成功')
  load()
}
onMounted(load)
</script>
