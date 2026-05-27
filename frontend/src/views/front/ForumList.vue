<template>
  <div class="forum-page container-1160">
    <section class="forum-banner banner-frame">
      <img :src="getImageUrl(banner?.image || '/upload/banner_list.jpg')" alt="" />
      <div class="banner-overlay">
        <h2>校园论坛</h2>
        <p>发布求购、急出和交易经验 · 提升校园闲置流转效率</p>
      </div>
    </section>

    <section class="filter-card card-s14">
      <el-input v-model="query.keyword" placeholder="搜索帖子" clearable @keyup.enter="load" />
      <el-select v-model="query.post_type" placeholder="类型" clearable>
        <el-option label="求购" value="求购" />
        <el-option label="急出" value="急出" />
        <el-option label="交流" value="交流" />
      </el-select>
      <el-button type="primary" @click="load">查询</el-button>
      <el-button type="primary" class="publish-btn" @click="openPublish">发布帖子</el-button>
    </section>

    <section class="post-list card-s14">
      <div class="section-title"><span class="mark"></span>全部帖子</div>
      <div v-for="post in posts" :key="post.id" class="post-item" @click="$router.push(`/forum/${post.id}`)">
        <el-avatar :src="getImageUrl(post.user_avatar)" :size="44" class="post-avatar" />
        <div class="post-main">
          <div class="post-title">
            <el-tag v-if="post.top" type="warning" size="small">置顶</el-tag>
            <el-tag size="small">{{ post.post_type }}</el-tag>
            <span>{{ post.title }}</span>
          </div>
          <div class="post-content">{{ postSummary(post.content) }}</div>
          <div class="post-meta">{{ post.user_name }} · {{ post.create_time }}</div>
        </div>
        <div class="post-stats">
          <span>{{ post.view_count }} 浏览</span>
          <span>{{ post.reply_count }} 回复</span>
        </div>
      </div>
      <el-empty v-if="!posts.length" description="暂无帖子" />
      <el-pagination
        v-if="total > query.size"
        layout="prev, pager, next"
        :total="total"
        :page-size="query.size"
        v-model:current-page="query.page"
        @current-change="load"
      />
    </section>

    <el-dialog v-model="publishVisible" title="发布帖子" width="760px" destroy-on-close>
      <el-form :model="form" label-width="80px">
        <el-form-item label="类型">
          <el-radio-group v-model="form.post_type">
            <el-radio-button label="求购" />
            <el-radio-button label="急出" />
            <el-radio-button label="交流" />
          </el-radio-group>
        </el-form-item>
        <el-form-item label="标题"><el-input v-model="form.title" maxlength="100" show-word-limit /></el-form-item>
        <el-form-item label="内容">
          <MediaEditor v-model="form.content" placeholder="请输入帖子内容，支持图文..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="publishVisible = false">取消</el-button>
        <el-button type="primary" @click="submit">发布</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { forumApi } from '@/api/forum'
import { bannerApi } from '@/api/banner'
import { getImageUrl } from '@/utils/image'
import { isHtmlEmpty, stripHtml } from '@/utils/text'
import MediaEditor from '@/components/MediaEditor.vue'

function postSummary(content) {
  const text = stripHtml(content)
  return text.length > 80 ? `${text.slice(0, 80)}...` : text
}

const router = useRouter()
const posts = ref([])
const total = ref(0)
const banner = ref(null)
const publishVisible = ref(false)
const query = reactive({ page: 1, size: 10, keyword: '', post_type: '' })
const form = reactive({ title: '', content: '', post_type: '交流' })

async function load() {
  const res = await forumApi.posts(query)
  posts.value = res.data.records || []
  total.value = res.data.total || 0
}

function openPublish() {
  if (!localStorage.getItem('token') || localStorage.getItem('role') !== 'user') {
    ElMessage.warning('请先登录后发布')
    router.push('/login')
    return
  }
  form.title = ''
  form.content = ''
  form.post_type = '交流'
  publishVisible.value = true
}

async function submit() {
  if (!form.title.trim() || isHtmlEmpty(form.content)) return ElMessage.warning('请填写标题和内容')
  const res = await forumApi.createPost(form)
  ElMessage.success('发布成功')
  publishVisible.value = false
  router.push(`/forum/${res.data.id}`)
}

onMounted(async () => {
  const b = await bannerApi.list({ position: 'list', status: 1 })
  banner.value = (b.data || [])[0]
  load()
})
</script>

<style scoped>
.forum-page { padding-bottom: 40px; }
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

.filter-card {
  display: grid;
  grid-template-columns: 1fr 160px 90px auto;
  gap: 12px;
  margin-bottom: 16px;
  align-items: center;
}
.publish-btn { justify-self: end; }

.section-title {
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 16px;
  display: flex;
  align-items: center;
  gap: 8px;
  letter-spacing: 2px;
}
.section-title .mark {
  display: inline-block;
  width: 4px;
  height: 18px;
  background: var(--accent-color);
}

.post-item {
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 16px 0;
  border-bottom: 1px dashed var(--border-color);
  cursor: pointer;
}
.post-item:hover .post-title span:last-child { color: var(--primary-color); }
.post-avatar { flex-shrink: 0; margin-top: 2px; }
.post-main { min-width: 0; flex: 1; }
.post-title { display: flex; align-items: center; gap: 8px; font-weight: 700; font-size: 16px; }
.post-content { margin-top: 8px; color: var(--text-secondary); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.post-meta { margin-top: 8px; font-size: 12px; color: var(--text-muted); }
.post-stats {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 8px;
  color: var(--text-muted);
  font-size: 13px;
  width: 90px;
  text-align: right;
  flex-shrink: 0;
}
</style>
