<template>
  <div class="admin-login">
    <div class="bg"></div>
    <div class="mask"></div>
    <div class="box">
      <div class="brand">
        <div class="mark">❖</div>
        <div class="txt">
          <div class="t1">管理员后台</div>
          <div class="t2">CAMPUS · FLEA · MARKET · ADMIN</div>
        </div>
      </div>
      <div class="gold-line"></div>
      <el-form :model="form" label-position="top" @submit.prevent="onLogin">
        <el-form-item label="管理员账号">
          <el-input v-model="form.username" size="large" prefix-icon="User" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" size="large" prefix-icon="Lock" show-password />
        </el-form-item>
        <el-button type="primary" size="large" class="submit" :loading="loading" @click="onLogin">登 录 后 台</el-button>
        <div class="links">
          <router-link to="/">返回首页</router-link>
        </div>
      </el-form>
      <div class="bottom"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { userApi } from '@/api/user'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const form = reactive({ username: '', password: '' })
const loading = ref(false)
async function onLogin() {
  if (!form.username || !form.password) return ElMessage.warning('请输入用户名和密码')
  loading.value = true
  try {
    const res = await userApi.login({ ...form, role: 'admin' })
    userStore.setLogin(res.data)
    ElMessage.success('登录成功')
    router.push('/admin/dashboard')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.admin-login {
  min-height: 100vh;
  background: #1C1C1E;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}
.bg {
  position: absolute; inset: 0;
  background: url('/upload/admin_login_bg.jpg') center/cover no-repeat;
}
.mask {
  position: absolute; inset: 0;
  background: linear-gradient(135deg, rgba(28,28,30,0.78), rgba(124,45,59,0.55));
}
.box {
  position: relative; z-index: 2;
  width: 440px;
  padding: 40px;
  background: #fff;
  border-radius: 14px;
  border-top: 4px solid var(--accent-color);
  box-shadow: 0 20px 60px rgba(0,0,0,0.6);
}
.brand { display: flex; align-items: center; gap: 10px; margin-bottom: 10px; }
.mark { font-size: 38px; color: var(--accent-color); }
.txt .t1 { font-size: 22px; color: var(--primary-color); letter-spacing: 4px; font-weight: 700; }
.txt .t2 { font-size: 10px; color: var(--accent-dark); letter-spacing: 3px; }
.gold-line { height: 2px; background: linear-gradient(90deg, transparent, var(--accent-color), transparent); margin: 16px 0 22px; }
.submit {
  width: 100%;
  background: var(--primary-color);
  border-color: var(--primary-color);
  letter-spacing: 8px;
  margin-top: 6px;
}
.submit:hover { background: var(--primary-dark); border-color: var(--primary-dark); }
.links { text-align: center; margin-top: 12px; font-size: 13px; }
.links a { color: var(--primary-color); }
.bottom { text-align: center; margin-top: 16px; font-size: 12px; color: var(--text-muted); letter-spacing: 2px; }
</style>
