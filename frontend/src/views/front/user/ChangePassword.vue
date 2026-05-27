<template>
  <div class="card-s14">
    <div class="title-bar">修改密码</div>
    <el-form :model="form" label-width="100px" style="max-width:460px">
      <el-form-item label="原密码"><el-input v-model="form.old_password" type="password" show-password /></el-form-item>
      <el-form-item label="新密码"><el-input v-model="form.new_password" type="password" show-password /></el-form-item>
      <el-form-item label="确认密码"><el-input v-model="form.confirm" type="password" show-password /></el-form-item>
      <el-form-item><el-button type="primary" @click="submit">确认修改</el-button></el-form-item>
    </el-form>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { userApi } from '@/api/user'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const form = reactive({ old_password: '', new_password: '', confirm: '' })
async function submit() {
  if (!form.old_password || !form.new_password) return ElMessage.warning('请填写完整')
  if (form.new_password !== form.confirm) return ElMessage.warning('两次新密码不一致')
  await userApi.changePassword({ old_password: form.old_password, new_password: form.new_password })
  ElMessage.success('密码已修改，请重新登录')
  userStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
</style>
