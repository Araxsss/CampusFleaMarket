<template>
  <div class="front-layout">
    <!-- 顶部信息条 -->
    <div class="top-strip">
      <div class="container-1160 top-strip-inner">
        <span class="welcome">欢迎光临 · 校园二手物品交易数据分析与可视化平台</span>
        <div class="top-right">
          <template v-if="userStore.token && userStore.role === 'user'">
            <span class="hi">你好，{{ userStore.userInfo?.real_name || userStore.userInfo?.username }}</span>
            <router-link to="/user/profile">个人中心</router-link>
            <a href="javascript:;" @click="logout">退出</a>
          </template>
          <template v-else>
            <router-link to="/login">登录</router-link>
            <span class="sep">|</span>
            <router-link to="/register">注册</router-link>
          </template>
          <span class="sep">|</span>
          <router-link to="/admin/login">管理员入口</router-link>
        </div>
      </div>
    </div>

    <!-- 主导航 -->
    <header class="main-header">
      <div class="container-1160 header-inner">
        <router-link to="/" class="brand">
          <span class="brand-icon">❖</span>
          <span class="brand-text">校园二手物品交易数据分析与可视化</span>
  
        </router-link>
        <nav class="main-nav">
          <router-link to="/" :class="{ 'nav-active': isActiveNav('home') }">首页</router-link>
          <router-link to="/goods" :class="{ 'nav-active': isActiveNav('goods') }">全部商品</router-link>
          <router-link to="/forum" :class="{ 'nav-active': isActiveNav('forum') }">校园论坛</router-link>
          <router-link to="/notice" :class="{ 'nav-active': isActiveNav('notice') }">系统公告</router-link>
          <router-link v-if="userStore.token && userStore.role === 'user'" to="/user/publish" :class="{ 'nav-active': isActiveNav('publish') }">发布闲置</router-link>
          <router-link v-if="userStore.token && userStore.role === 'user'" to="/user/profile" :class="{ 'nav-active': isActiveNav('user') }">用户中心</router-link>
        </nav>
      </div>
    </header>
    <div class="gold-line"></div>

    <!-- 路由内容 -->
    <main class="main-content">
      <router-view />
    </main>

    <!-- 页脚（已移除“平台服务/帮助中心”栏目） -->
    <footer class="main-footer">
      <div class="container-1160 footer-inner">
        <div class="footer-logo">校园二手物品交易数据分析与可视化 · 循环校园</div>
        <div class="footer-contact">
          <span>邮箱：campus@market.edu</span>
          <span>电话：400-000-1234</span>
        </div>
      </div>
      <div class="footer-copy">
        © 校园二手物品交易数据分析与可视化 ·
        <router-link to="/admin/login">管理入口</router-link>
      </div>
    </footer>

    <el-backtop :right="24" :bottom="24" />
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
const userStore = useUserStore()
const route = useRoute()
const router = useRouter()
const currentPath = computed(() => route.path)
function logout() {
  userStore.logout()
  router.push('/')
}
function isActiveNav(key) {
  if (key === 'home') return currentPath.value === '/'
  if (key === 'goods') return currentPath.value.startsWith('/goods')
  if (key === 'forum') return currentPath.value.startsWith('/forum')
  if (key === 'notice') return currentPath.value.startsWith('/notice')
  if (key === 'publish') return currentPath.value.startsWith('/user/publish')
  if (key === 'user') return currentPath.value.startsWith('/user')
  return false
}
</script>

<style scoped>
.front-layout {
  background: var(--bg-color);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

/* 顶部细长信息条 */
.top-strip {
  background: #1C1C1E;
  color: #C9A96E;
  font-size: 12px;
  line-height: 34px;
}
.top-strip-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.top-right a {
  color: #C9A96E;
  margin: 0 6px;
}
.top-right a:hover { color: #FFDFA6; }
.top-right .sep { color: #555; margin: 0 4px; }
.top-right .hi { color: #fff; margin-right: 12px; }

/* 主导航 */
.main-header {
  background: var(--header-bg);
  color: #fff;
}
.header-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 82px;
}
.brand {
  display: flex;
  align-items: baseline;
  gap: 8px;
  color: var(--accent-color);
}
.brand-icon {
  font-size: 32px;
  color: var(--accent-color);
}
.brand-text {
  font-size: 24px;
  font-weight: 700;
  letter-spacing: 4px;
  color: var(--accent-color);
}
.brand-sub {
  font-size: 11px;
  letter-spacing: 3px;
  color: rgba(255,255,255,0.65);
  margin-left: 4px;
}
.main-nav {
  display: flex;
  gap: 34px;
}
.main-nav a {
  color: #fff;
  font-size: 15px;
  position: relative;
  padding: 6px 0;
  letter-spacing: 1px;
}
.main-nav a:hover { color: var(--accent-color); }
.main-nav .nav-active {
  color: var(--accent-color);
}
.main-nav .nav-active::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: -6px;
  height: 2px;
  background: var(--accent-color);
}
.gold-line {
  height: 2px;
  background: var(--accent-color);
}

.main-content {
  flex: 1;
  padding: 0 0 60px;
}

/* 页脚 */
.main-footer {
  background: #1C1C1E;
  color: #CFCBC5;
  padding-top: 20px;
}
.footer-inner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #3A3A3A;
}
.footer-logo {
  font-size: 18px;
  color: var(--accent-color);
  letter-spacing: 2px;
}
.footer-contact {
  display: flex;
  gap: 20px;
  font-size: 13px;
  color: #9A9A9A;
}
.footer-copy {
  text-align: center;
  padding: 14px 0;
  font-size: 12px;
  color: #6B6B6B;
}
.footer-copy a {
  color: #C9A96E;
}
.footer-copy a:hover {
  color: #FFDFA6;
}

</style>
