<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-select v-model="filter.position" clearable placeholder="位置" style="width:160px">
        <el-option label="首页" value="home" />
        <el-option label="列表页" value="list" />
        <el-option label="详情页" value="detail" />
        <el-option label="用户中心" value="user" />
        <el-option label="登录页" value="login" />
      </el-select>
      <el-button type="primary" @click="load">查询</el-button>
      <el-button type="primary" @click="openDialog()">新增 Banner</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column label="图片" width="160">
        <template #default="{row}"><el-image :src="getImageUrl(row.image)" style="width:120px;height:60px" fit="cover" /></template>
      </el-table-column>
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="position" label="位置" width="110" />
      <el-table-column prop="sort" label="排序" width="90" />
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '启用' : '停用' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="创建时间" width="170" />
      <el-table-column label="操作" width="200" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>
    <el-dialog v-model="dialog" :title="form.id ? '编辑 Banner' : '新增 Banner'" width="520px">
      <el-form :model="form" label-width="90px">
        <el-form-item label="标题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="位置">
          <el-select v-model="form.position" style="width:100%">
            <el-option label="首页" value="home" />
            <el-option label="列表页" value="list" />
            <el-option label="详情页" value="detail" />
            <el-option label="用户中心" value="user" />
            <el-option label="登录页" value="login" />
          </el-select>
        </el-form-item>
        <el-form-item label="图片">
          <el-upload :action="uploadUrl" :headers="uploadHeaders()" :show-file-list="false" name="file" :on-success="onImg">
            <img v-if="form.image" :src="getImageUrl(form.image)" style="width:200px;height:100px;object-fit:cover;border-radius:6px" />
            <el-button v-else>上传图片</el-button>
          </el-upload>
        </el-form-item>
        <el-form-item label="跳转"><el-input v-model="form.link" placeholder="可选，跳转链接" /></el-form-item>
        <el-form-item label="排序"><el-input-number v-model="form.sort" :min="0" /></el-form-item>
        <el-form-item label="状态"><el-switch v-model="form.status" :active-value="1" :inactive-value="0" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialog = false">取消</el-button>
        <el-button type="primary" @click="save">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { bannerApi } from '@/api/banner'
import { uploadUrl, uploadHeaders, getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const list = ref([])
const loading = ref(false)
const filter = reactive({ position: '' })
const dialog = ref(false)
const form = reactive({ id: 0, title: '', image: '', link: '', position: 'home', sort: 0, status: 1 })

async function load() {
  loading.value = true
  try {
    const res = await bannerApi.list(filter)
    list.value = res.data || []
  } finally { loading.value = false }
}
function openDialog(row) {
  if (row) Object.assign(form, row)
  else { form.id = 0; form.title = ''; form.image = ''; form.link = ''; form.position = 'home'; form.sort = 0; form.status = 1 }
  dialog.value = true
}
function onImg(res) { if (res.code === 200) form.image = res.data }
async function save() {
  if (!form.image) return ElMessage.warning('请上传图片')
  if (form.id) await bannerApi.update(form.id, form)
  else await bannerApi.create(form)
  ElMessage.success('保存成功')
  dialog.value = false
  load()
}
async function del(id) { await bannerApi.delete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>
