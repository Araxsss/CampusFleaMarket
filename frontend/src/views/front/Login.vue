<template>
  <div class="login-page">
    <div class="login-bg" :style="{ backgroundImage: `url(${getImageUrl('/upload/banner_login.jpg')})` }"></div>
    <div class="login-overlay"></div>
    <div class="login-box">
      <div class="brand">
        <div class="mark">❖</div>
        <div class="text">
          <div class="t1">校园闲置</div>
          <div class="t2">CAMPUS · FLEA · MARKET</div>
        </div>
      </div>
      <h2>欢迎登录</h2>
      <p class="sub">校园二手物品交易数据分析与可视化平台</p>
      <el-form :model="form" label-position="top" @submit.prevent="onLogin">
        <el-form-item label="用户名">
          <el-input v-model="form.username" size="large" prefix-icon="User" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" size="large" prefix-icon="Lock" placeholder="请输入密码" show-password />
        </el-form-item>
        <el-button type="primary" size="large" class="submit" :loading="loading" @click="onLogin">登 录</el-button>
        <div class="links">
          <router-link to="/forgot">忘记密码？</router-link>
          <router-link to="/register">注册账号 →</router-link>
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
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'
import { getImageUrl } from '@/utils/image'

const router = useRouter()
const userStore = useUserStore()
const form = reactive({ username: '', password: '' })
const loading = ref(false)

async function onLogin() {
  if (!form.username || !form.password) return ElMessage.warning('请填写用户名和密码')
  loading.value = true
  try {
    const res = await userApi.login({ ...form, role: 'user' })
    userStore.setLogin(res.data)
    ElMessage.success('登录成功')
    router.push('/')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #1C1C1E;
}
.login-bg {
  position: absolute; inset: 0;
  background-size: cover;
  background-position: center;
}
.login-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.4));
}
.login-box {
  position: relative;
  z-index: 2;
  width: 420px;
  padding: 40px;
  background: #FFFFFF;
  border-radius: 14px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.5);
  border-top: 4px solid var(--accent-color);
}
.brand { display: flex; align-items: center; gap: 10px; margin-bottom: 24px; }
.mark { font-size: 36px; color: var(--accent-color); }
.text .t1 { font-size: 22px; color: var(--primary-color); letter-spacing: 4px; font-weight: 700; }
.text .t2 { font-size: 10px; color: var(--accent-dark); letter-spacing: 3px; }
.login-box h2 {
  margin: 0;
  font-size: 22px;
  color: var(--primary-color);
  letter-spacing: 2px;
}
.sub { color: var(--text-muted); font-size: 12px; margin-bottom: 24px; }
.submit {
  width: 100%;
  background: var(--primary-color);
  border-color: var(--primary-color);
  letter-spacing: 8px;
  margin-top: 8px;
}
.submit:hover { background: var(--primary-dark); border-color: var(--primary-dark); }
.links {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-top: 14px;
  font-size: 13px;
}
.links a { color: var(--primary-color); }
</style>
