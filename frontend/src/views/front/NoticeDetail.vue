<template>
  <div class="notice-detail container-1160">
    <section class="notice-banner banner-frame">
      <img :src="getImageUrl('/upload/banner_notice.jpg')" alt="" />
      <div class="banner-overlay">
        <h2>公告详情</h2>
        <p>校园二手 · 信息与通知详情</p>
      </div>
    </section>
    <div class="card-s14" v-loading="loading">
      <div v-if="notice.id">
        <h1 class="title">{{ notice.title }}</h1>
        <div class="meta">发布时间：{{ notice.create_time }}</div>
        <div class="gold-line"></div>
        <div class="content" v-html="notice.content"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { noticeApi } from '@/api/notice'
import { getImageUrl } from '@/utils/image'

const route = useRoute()
const notice = ref({})
const loading = ref(false)
async function load() {
  loading.value = true
  try {
    const res = await noticeApi.detail(route.params.id)
    notice.value = res.data
  } finally {
    loading.value = false
  }
}
onMounted(load)
</script>

<style scoped>
.notice-detail { padding-bottom: 40px; }
.notice-banner {
  position: relative;
  height: 180px;
  overflow: hidden;
  margin-bottom: 20px;
  width: 100%;
  margin-left: 0;
  border-left: 0;
  border-right: 0;
  border-radius: 0;
}
.notice-banner img { width: 100%; height: 100%; object-fit: cover; display: block; }
.notice-banner .banner-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,0.4), rgba(0,0,0,0.35));
  display: flex;
  flex-direction: column;
  justify-content: center;
  color: #fff;
  padding: 0 60px;
}
.notice-banner .banner-overlay h2 {
  margin: 0 0 8px;
  font-size: 28px;
  letter-spacing: 4px;
  color: var(--accent-color);
}
.notice-banner .banner-overlay p { margin: 0; color: #EFEFEF; letter-spacing: 2px; font-size: 14px; }
.title { text-align: center; color: var(--primary-color); letter-spacing: 2px; margin: 0 0 8px; }
.meta { text-align: center; color: var(--text-muted); font-size: 13px; margin-bottom: 10px; }
.gold-line {
  height: 2px;
  background: linear-gradient(90deg, transparent, var(--accent-color), transparent);
  margin: 16px 0 20px;
}
.content {
  font-family: inherit;
  line-height: 1.9;
  font-size: 15px;
}
.content :deep(img) { max-width: 100%; height: auto; }
</style>
