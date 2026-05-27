<template>
  <div class="card-s14">
    <div class="title-bar">个人资料</div>
    <el-form :model="form" label-width="100px" style="max-width:640px">
      <el-form-item label="头像">
        <el-upload
          :action="uploadUrl"
          :headers="uploadHeaders()"
          :show-file-list="false"
          name="file"
          :on-success="onUploadSuccess"
        >
          <el-avatar :src="getImageUrl(form.avatar)" :size="80" class="avatar" />
          <el-button text style="margin-left:14px" type="primary" class="avatar-upload-btn">
            <el-icon><Upload /></el-icon> 更换头像
          </el-button>
        </el-upload>
      </el-form-item>
      <el-form-item label="用户名"><el-input v-model="form.username" disabled /></el-form-item>
      <el-form-item label="真实姓名"><el-input v-model="form.real_name" /></el-form-item>
      <el-form-item label="手机号"><el-input v-model="form.phone" /></el-form-item>
      <el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item>
      <el-form-item label="性别">
        <el-radio-group v-model="form.gender">
          <el-radio value="男">男</el-radio>
          <el-radio value="女">女</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item label="校区">
        <el-select v-model="form.campus" style="width:200px">
          <el-option label="主校区" value="主校区" />
          <el-option label="东校区" value="东校区" />
          <el-option label="西校区" value="西校区" />
          <el-option label="南校区" value="南校区" />
          <el-option label="北校区" value="北校区" />
        </el-select>
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="save">保存修改</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup>
import { reactive, onMounted } from 'vue'
import { userApi } from '@/api/user'
import { useUserStore } from '@/store/user'
import { uploadUrl, uploadHeaders, getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const userStore = useUserStore()
const form = reactive({
  username: '', real_name: '', phone: '', email: '', gender: '', campus: '', avatar: '',
})

async function load() {
  const res = await userApi.info()
  Object.assign(form, res.data)
}
async function save() {
  const res = await userApi.update(form)
  userStore.updateInfo(res.data)
  ElMessage.success('保存成功')
}
function onUploadSuccess(res) {
  if (res.code === 200) {
    form.avatar = res.data
    ElMessage.success('头像已上传，请保存')
  }
}
onMounted(load)
</script>

<style scoped>
.title-bar {
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 2px;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 2px solid var(--accent-color);
}
.avatar { border: 2px solid var(--accent-color); }
.avatar-upload-btn { color: #fff !important; }
</style>
