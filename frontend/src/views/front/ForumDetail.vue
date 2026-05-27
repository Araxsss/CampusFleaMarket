<template>
  <div class="forum-detail container-1160" v-loading="loading">
    <section class="forum-banner banner-frame">
      <img :src="getImageUrl(banner?.image || '/upload/banner_detail.jpg')" alt="" />
      <div class="banner-overlay">
        <h2>帖子详情</h2>
        <p>校园交流 · 求购急出 · 真实互动</p>
      </div>
    </section>

    <section v-if="post.id" class="post-card card-s14">
      <div class="post-title">
        <el-tag>{{ post.post_type }}</el-tag>
        <h1>{{ post.title }}</h1>
      </div>
      <div class="post-meta">
        <el-avatar :src="getImageUrl(post.user_avatar)" :size="34" />
        <span>{{ post.user_name }}</span>
        <span>{{ post.create_time }}</span>
        <span>{{ post.view_count }} 浏览</span>
      </div>
      <div class="post-content rich-content" v-html="post.content"></div>
    </section>
    <section class="reply-card card-s14">
      <div class="section-title">全部回复（{{ replies.length }}）</div>
      <div v-for="reply in replies" :key="reply.id" class="reply-item">
        <el-avatar :src="getImageUrl(reply.user_avatar)" :size="32" />
        <div>
          <div class="reply-meta">{{ reply.user_name }} · {{ reply.create_time }}</div>
          <div class="reply-content">{{ reply.content }}</div>
        </div>
      </div>
      <el-empty v-if="!replies.length" description="暂无回复" />
      <div class="reply-editor">
        <el-input v-model="replyContent" type="textarea" :rows="3" placeholder="参与讨论..." />
        <el-button type="primary" @click="submitReply">回复</el-button>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { forumApi } from '@/api/forum'
import { bannerApi } from '@/api/banner'
import { getImageUrl } from '@/utils/image'

const route = useRoute()
const router = useRouter()
const post = ref({})
const banner = ref(null)
const loading = ref(false)
const replyContent = ref('')
const replies = computed(() => post.value.replies || [])

async function load() {
  loading.value = true
  try {
    const res = await forumApi.detail(route.params.id)
    post.value = res.data
  } finally {
    loading.value = false
  }
}

async function submitReply() {
  if (!localStorage.getItem('token') || localStorage.getItem('role') !== 'user') {
    ElMessage.warning('请先登录后回复')
    router.push('/login')
    return
  }
  if (!replyContent.value.trim()) return ElMessage.warning('请输入回复内容')
  await forumApi.reply(route.params.id, { content: replyContent.value })
  ElMessage.success('回复成功')
  replyContent.value = ''
  load()
}

onMounted(async () => {
  const b = await bannerApi.list({ position: 'detail', status: 1 })
  banner.value = (b.data || [])[0]
  load()
})
</script>

<style scoped>
.forum-detail { padding-bottom: 40px; }
.forum-banner {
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
.forum-banner img { width: 100%; height: 100%; object-fit: cover; display: block; }
.forum-banner .banner-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,0.4), rgba(0,0,0,0.35));
  display: flex;
  flex-direction: column;
  justify-content: center;
  color: #fff;
  padding: 0 60px;
}
.forum-banner .banner-overlay h2 {
  margin: 0 0 8px;
  font-size: 28px;
  letter-spacing: 4px;
  color: var(--accent-color);
}
.forum-banner .banner-overlay p { margin: 0; color: #EFEFEF; letter-spacing: 2px; font-size: 14px; }

.post-card { margin-bottom: 16px; }
.post-title { display: flex; align-items: center; gap: 12px; }
.post-title h1 { margin: 0; font-size: 24px; letter-spacing: 1px; }
.post-meta { display: flex; align-items: center; gap: 12px; margin-top: 14px; color: var(--text-muted); font-size: 13px; }
.post-content { margin-top: 20px; line-height: 1.9; color: var(--text-primary); }
.rich-content :deep(img) { max-width: 100%; height: auto; }
.rich-content :deep(p) { margin: 0 0 12px; }
.section-title { font-size: 17px; font-weight: 700; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); }
.reply-item { display: flex; gap: 12px; padding: 16px 0; border-bottom: 1px dashed var(--border-color); }
.reply-meta { color: var(--text-muted); font-size: 12px; margin-bottom: 6px; }
.reply-content { color: var(--text-primary); line-height: 1.7; }
.reply-editor { display: grid; grid-template-columns: 1fr 90px; gap: 12px; margin-top: 16px; align-items: end; }
</style>
