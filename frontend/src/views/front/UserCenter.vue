<template>
  <div class="user-center container-1160">
    <!-- 用户中心 Banner -->
    <section class="user-banner banner-frame">
      <img :src="getImageUrl('/upload/banner_user.jpg')" alt="" />
      <div class="banner-overlay">
        <el-avatar :src="getImageUrl(userStore.userInfo?.avatar)" :size="80" class="avatar" />
        <div class="info">
          <div class="hi">Hi，{{ userStore.userInfo?.real_name || userStore.userInfo?.username }}</div>
          <div class="sub">{{ userStore.userInfo?.campus }} · 校园二手交易资深买家</div>
        </div>
      </div>
    </section>

    <div class="user-body">
      <aside class="side-nav card-s14">
        <div class="nav-title">个人中心</div>
        <el-menu :default-active="$route.path" :router="true" class="nav-menu">
          <el-menu-item index="/user/seller-dashboard"><el-icon><DataLine /></el-icon>卖家看板</el-menu-item>
          <el-menu-item index="/user/profile"><el-icon><User /></el-icon>个人资料</el-menu-item>
          <el-menu-item index="/user/publish"><el-icon><Plus /></el-icon>发布闲置</el-menu-item>
          <el-menu-item index="/user/my-goods"><el-icon><Goods /></el-icon>我发布的</el-menu-item>
          <el-menu-item index="/user/my-orders"><el-icon><Document /></el-icon>我的订单</el-menu-item>
          <el-menu-item index="/user/my-favorites"><el-icon><Star /></el-icon>我的收藏</el-menu-item>
          <el-menu-item index="/user/my-comments"><el-icon><ChatDotSquare /></el-icon>我的评价</el-menu-item>
          <el-menu-item index="/user/my-posts"><el-icon><ChatLineSquare /></el-icon>我的帖子</el-menu-item>
          <el-menu-item index="/user/chat"><el-icon><Message /></el-icon>交易沟通</el-menu-item>
          <el-menu-item index="/user/feedback"><el-icon><Promotion /></el-icon>意见反馈</el-menu-item>
          <el-menu-item index="/user/password"><el-icon><Lock /></el-icon>修改密码</el-menu-item>
        </el-menu>
      </aside>
      <main class="side-main">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { useUserStore } from '@/store/user'
import { getImageUrl } from '@/utils/image'
const userStore = useUserStore()
</script>

<style scoped>
.user-center { padding-bottom: 40px; }
.user-banner {
  position: relative;
  height: 160px;
  overflow: hidden;
  margin-bottom: 20px;
  width: 100%;
  margin-left: 0;
  border-left: 0;
  border-right: 0;
  border-radius: 0;
}
.user-banner img { width: 100%; height: 100%; object-fit: cover; }
.banner-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,0.4), rgba(0,0,0,0.35));
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 0 40px;
  color: #fff;
}
.avatar { border: 3px solid var(--accent-color); }
.info .hi { font-size: 22px; color: var(--accent-color); letter-spacing: 2px; }
.info .sub { color: #EFEFEF; font-size: 13px; letter-spacing: 1px; margin-top: 6px; }

.user-body {
  display: grid;
  grid-template-columns: 220px 1fr;
  gap: 20px;
  min-width: 0;
}
.side-nav { padding: 0; overflow: hidden; }
.nav-title {
  padding: 14px 20px;
  background: var(--primary-color);
  color: #fff;
  letter-spacing: 3px;
  border-bottom: 2px solid var(--accent-color);
}
.nav-menu { border-right: none; }
.nav-menu :deep(.el-menu-item.is-active) {
  color: var(--primary-color) !important;
  background: var(--primary-light) !important;
  border-left: 3px solid var(--accent-color);
}
.side-main {
  min-height: 400px;
  min-width: 0;
  width: 100%;
}
.side-main :deep(.card-s14) {
  min-width: 0;
}
.side-main :deep(.el-table) {
  width: 100%;
}
.side-main :deep(.el-table .cell) {
  min-width: 0;
  word-break: break-all;
}
</style>
