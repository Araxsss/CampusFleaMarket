<template>
  <div class="login-page">
    <div class="login-bg" :style="{ backgroundImage: `url(${getImageUrl('/upload/banner_login.jpg')})` }"></div>
    <div class="login-overlay"></div>
    <div class="login-box">
      <div class="brand">
        <div class="mark">❖</div>
        <div class="text">
          <div class="t1">找回密码</div>
          <div class="t2">邮箱验证 · 重置密码</div>
        </div>
      </div>
      <p class="tip">系统会把一段随机新密码发送到您注册时填写的邮箱，登录后请及时修改。</p>
      <el-form :model="form" label-position="top" @submit.prevent="submit">
        <el-form-item label="用户名">
          <el-input v-model="form.username" size="large" />
        </el-form-item>
        <el-form-item label="注册邮箱">
          <el-input v-model="form.email" size="large" placeholder="请输入注册时的邮箱" />
        </el-form-item>
        <el-button type="primary" size="large" class="submit" :loading="loading" @click="submit">发 送 新 密 码</el-button>
        <div class="links">
          <router-link to="/login">← 返回登录</router-link>
          <router-link to="/">返回首页</router-link>
        </div>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { userApi } from '@/api/user'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getImageUrl } from '@/utils/image'

const router = useRouter()
const loading = ref(false)
const form = reactive({ username: '', email: '' })
async function submit() {
  if (!form.username || !form.email) return ElMessage.warning('请填写用户名和邮箱')
  loading.value = true
  try {
    const res = await userApi.forgot(form)
    ElMessageBox.alert(res.msg || '新密码已发送至您的邮箱，请查收', '密码重置成功')
    router.push('/login')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page { min-height: 100vh; position: relative; display: flex; align-items: center; justify-content: center; background: #1C1C1E; }
.login-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.login-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.4)); }
.login-box {
  position: relative; z-index: 2;
  width: 420px;
  padding: 40px;
  background: #fff;
  border-radius: 14px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.5);
  border-top: 4px solid var(--accent-color);
}
.brand { display: flex; align-items: center; gap: 10px; margin-bottom: 16px; }
.mark { font-size: 34px; color: var(--accent-color); }
.text .t1 { font-size: 22px; color: var(--primary-color); letter-spacing: 3px; font-weight: 700; }
.text .t2 { font-size: 11px; color: var(--accent-dark); letter-spacing: 3px; }
.tip {
  color: var(--text-secondary);
  background: var(--accent-light);
  padding: 10px 12px;
  border-left: 3px solid var(--accent-color);
  border-radius: 4px;
  margin: 0 0 14px;
  font-size: 13px;
  line-height: 1.6;
}
.submit { width: 100%; background: var(--primary-color); border-color: var(--primary-color); letter-spacing: 4px; }
.submit:hover { background: var(--primary-dark); border-color: var(--primary-dark); }
.links { display: flex; justify-content: space-between; margin-top: 14px; font-size: 13px; }
.links a { color: var(--primary-color); }
</style>
