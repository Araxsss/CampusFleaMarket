<template>
  <div class="login-page">
    <div class="login-bg" :style="{ backgroundImage: `url(${getImageUrl('/upload/banner_login.jpg')})` }"></div>
    <div class="login-overlay"></div>
    <div class="login-box">
      <div class="brand">
        <div class="mark">❖</div>
        <div class="text">
          <div class="t1">校园闲置</div>
          <div class="t2">注 册 新 账 号</div>
        </div>
      </div>
      <el-form :model="form" label-position="top" @submit.prevent="onSubmit">
        <el-form-item label="用户名">
          <el-input v-model="form.username" size="large" placeholder="字母/数字组合" />
        </el-form-item>
        <el-form-item label="密码">
          <el-input v-model="form.password" type="password" size="large" show-password placeholder="至少 6 位" />
        </el-form-item>
        <el-form-item label="真实姓名">
          <el-input v-model="form.real_name" size="large" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" size="large" />
        </el-form-item>
        <el-form-item label="邮箱（用于找回密码）">
          <el-input v-model="form.email" size="large" />
        </el-form-item>
        <el-form-item label="校区">
          <el-select v-model="form.campus" size="large" style="width:100%">
            <el-option label="主校区" value="主校区" />
            <el-option label="东校区" value="东校区" />
            <el-option label="西校区" value="西校区" />
            <el-option label="南校区" value="南校区" />
            <el-option label="北校区" value="北校区" />
          </el-select>
        </el-form-item>
        <el-button type="primary" size="large" class="submit" :loading="loading" @click="onSubmit">注 册</el-button>
        <div class="links">
          <router-link to="/login">← 已有账号 去登录</router-link>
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
import { ElMessage } from 'element-plus'
import { getImageUrl } from '@/utils/image'

const router = useRouter()
const loading = ref(false)
const form = reactive({
  username: '', password: '', real_name: '', phone: '', email: '', campus: '主校区',
})
async function onSubmit() {
  if (!form.username || !form.password) return ElMessage.warning('请填写用户名和密码')
  if (form.password.length < 6) return ElMessage.warning('密码至少 6 位')
  loading.value = true
  try {
    await userApi.register(form)
    ElMessage.success('注册成功，请登录')
    router.push('/login')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page { min-height: 100vh; position: relative; display: flex; align-items: center; justify-content: center; background: #1C1C1E; padding: 40px 0; }
.login-bg { position: absolute; inset: 0; background-size: cover; background-position: center; }
.login-overlay { position: absolute; inset: 0; background: linear-gradient(135deg, rgba(0, 0, 0, 0.35), rgba(0, 0, 0, 0.4)); }
.login-box {
  position: relative; z-index: 2;
  width: 460px;
  padding: 36px 40px;
  background: #fff;
  border-radius: 14px;
  box-shadow: 0 20px 60px rgba(0,0,0,0.5);
  border-top: 4px solid var(--accent-color);
}
.brand { display: flex; align-items: center; gap: 10px; margin-bottom: 18px; }
.mark { font-size: 34px; color: var(--accent-color); }
.text .t1 { font-size: 22px; color: var(--primary-color); letter-spacing: 4px; font-weight: 700; }
.text .t2 { font-size: 11px; color: var(--accent-dark); letter-spacing: 4px; }
.submit { width: 100%; background: var(--primary-color); border-color: var(--primary-color); letter-spacing: 8px; }
.submit:hover { background: var(--primary-dark); border-color: var(--primary-dark); }
.links { display: flex; justify-content: space-between; margin-top: 14px; font-size: 13px; }
.links a { color: var(--primary-color); }
</style>
