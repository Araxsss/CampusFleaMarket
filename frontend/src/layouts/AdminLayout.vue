<template>
  <el-container class="admin-layout">
    <el-aside width="220px" class="admin-aside">
      <div class="admin-logo">
        <span class="logo-mark">❖</span>
        <div class="logo-text">
          <div class="t1">校园闲置</div>
          <div class="t2">ADMIN</div>
        </div>
      </div>
      <el-menu
        :default-active="$route.path"
        :router="true"
        :unique-opened="true"
        background-color="#1C1C1E"
        text-color="#A0A0A5"
        active-text-color="#FFFFFF"
        class="admin-menu"
      >
        <el-menu-item index="/admin/dashboard">
          <el-icon><Odometer /></el-icon><span>数据概览</span>
        </el-menu-item>
        <el-sub-menu index="goods-group">
          <template #title><el-icon><Goods /></el-icon><span>商品管理</span></template>
          <el-menu-item index="/admin/goods">商品列表</el-menu-item>
          <el-menu-item index="/admin/goods/audit">待审核</el-menu-item>
          <el-menu-item index="/admin/category">商品分类</el-menu-item>
        </el-sub-menu>
        <el-sub-menu index="user-group">
          <template #title><el-icon><User /></el-icon><span>用户管理</span></template>
          <el-menu-item index="/admin/user">普通用户</el-menu-item>
          <el-menu-item index="/admin/admin-user">管理员</el-menu-item>
        </el-sub-menu>
        <el-menu-item index="/admin/order">
          <el-icon><Document /></el-icon><span>订单管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/comment">
          <el-icon><ChatDotSquare /></el-icon><span>评价管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/feedback">
          <el-icon><Promotion /></el-icon><span>意见反馈</span>
        </el-menu-item>
        <el-menu-item index="/admin/notice">
          <el-icon><Bell /></el-icon><span>系统公告</span>
        </el-menu-item>
        <el-menu-item index="/admin/banner">
          <el-icon><Picture /></el-icon><span>Banner 管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/forum">
          <el-icon><ChatLineSquare /></el-icon><span>论坛管理</span>
        </el-menu-item>
        <el-menu-item index="/admin/loginlog">
          <el-icon><Clock /></el-icon><span>登录日志</span>
        </el-menu-item>
        <el-menu-item index="/admin/statistics">
          <el-icon><DataLine /></el-icon><span>数据统计</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="admin-header">
        <div class="header-left">
          <span class="page-title">校园二手物品交易 · 数据分析与可视化后台</span>
        </div>
        <div class="header-right">
          <el-dropdown @command="onCommand">
            <span class="admin-name">
              <el-icon><Avatar /></el-icon>
              {{ userStore.userInfo?.real_name || userStore.userInfo?.username || 'admin' }}
              <el-icon style="margin-left:4px"><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="password">
                  <el-icon><Key /></el-icon> 修改密码
                </el-dropdown-item>
                <el-dropdown-item command="logout" divided>
                  <el-icon><SwitchButton /></el-icon> 退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main class="admin-main">
        <router-view />
      </el-main>
    </el-container>

    <el-dialog v-model="pwdVisible" title="修改密码" width="440px">
      <el-form :model="pwdForm" label-width="100px">
        <el-form-item label="原密码">
          <el-input v-model="pwdForm.old_password" type="password" show-password />
        </el-form-item>
        <el-form-item label="新密码">
          <el-input v-model="pwdForm.new_password" type="password" show-password />
        </el-form-item>
        <el-form-item label="确认新密码">
          <el-input v-model="pwdForm.confirm" type="password" show-password />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="pwdVisible = false">取消</el-button>
        <el-button type="primary" @click="submitPwd">保存</el-button>
      </template>
    </el-dialog>
  </el-container>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'
import { userApi } from '@/api/user'
const router = useRouter()
const userStore = useUserStore()
const pwdVisible = ref(false)
const pwdForm = reactive({ old_password: '', new_password: '', confirm: '' })

function onCommand(cmd) {
  if (cmd === 'logout') return onLogout()
  if (cmd === 'password') {
    pwdForm.old_password = ''
    pwdForm.new_password = ''
    pwdForm.confirm = ''
    pwdVisible.value = true
  }
}
function onLogout() {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/admin/login')
}
async function submitPwd() {
  if (!pwdForm.old_password || !pwdForm.new_password) return ElMessage.warning('请填写完整')
  if (pwdForm.new_password !== pwdForm.confirm) return ElMessage.warning('两次输入的新密码不一致')
  if (pwdForm.new_password.length < 6) return ElMessage.warning('新密码至少 6 位')
  await userApi.changePassword({ old_password: pwdForm.old_password, new_password: pwdForm.new_password })
  ElMessage.success('密码修改成功，请重新登录')
  pwdVisible.value = false
  userStore.logout()
  router.push('/admin/login')
}
</script>

<style scoped>
.admin-layout {
  min-height: 100vh;
  background: var(--bg-color);
}
.admin-aside {
  background: #1C1C1E;
  color: #A0A0A5;
  border-right: 1px solid #000;
}
.admin-logo {
  height: 64px;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 0 18px;
  border-bottom: 2px solid var(--accent-color);
  background: #141416;
}
.logo-mark {
  font-size: 26px;
  color: var(--accent-color);
}
.logo-text .t1 {
  color: #fff;
  font-size: 18px;
  letter-spacing: 3px;
  font-weight: 600;
}
.logo-text .t2 {
  color: var(--accent-color);
  font-size: 11px;
  letter-spacing: 4px;
}
.admin-menu {
  border-right: none;
}
.admin-menu :deep(.el-menu-item.is-active) {
  background: var(--primary-color) !important;
  color: #fff !important;
  border-left: 3px solid var(--accent-color);
}
.admin-menu :deep(.el-menu-item:hover),
.admin-menu :deep(.el-sub-menu__title:hover) {
  background: #2C2C2E !important;
  color: #fff !important;
}

.admin-header {
  background: var(--primary-color);
  color: #fff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 2px solid var(--accent-color);
  height: 60px;
  padding: 0 24px;
}
.page-title {
  color: #fff;
  font-size: 15px;
  letter-spacing: 2px;
}
.header-right {
  display: flex;
  align-items: center;
  gap: 18px;
}
.admin-name {
  color: var(--accent-color);
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  outline: none;
}
.admin-name:hover { color: #FFDFA6; }

.admin-main {
  padding: 20px;
  background: var(--bg-color);
  overflow-x: hidden;
}
</style>
