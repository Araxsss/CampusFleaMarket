<template>
  <div class="notice-page container-1160">
    <section class="notice-banner banner-frame">
      <img :src="getImageUrl('/upload/banner_notice.jpg')" alt="" />
      <div class="banner-overlay">
        <h2>公告与通知</h2>
        <p>平台规则 · 活动预告 · 重要提醒</p>
      </div>
    </section>
    <div class="card-s14">
      <div class="section-title"><span class="mark"></span>全部公告列表</div>
      <el-table :data="list" stripe style="width:100%" @row-click="goDetail">
        <el-table-column type="index" label="#" width="60" />
        <el-table-column label="标题">
          <template #default="{row}">
            <span v-if="row.top" class="gold-badge" style="margin-right:8px">置顶</span>
            <router-link :to="`/notice/${row.id}`" class="link">{{ row.title }}</router-link>
          </template>
        </el-table-column>
        <el-table-column prop="create_time" label="发布时间" width="200" />
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { noticeApi } from '@/api/notice'
import { getImageUrl } from '@/utils/image'

const router = useRouter()
const list = ref([])

async function load() {
  const res = await noticeApi.list({ status: 1 })
  list.value = res.data || []
}
function goDetail(row) { router.push(`/notice/${row.id}`) }
onMounted(load)
</script>

<style scoped>
.notice-page { padding-bottom: 40px; }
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
.section-title { font-size: 18px; font-weight: 700; margin-bottom: 16px; display: flex; align-items: center; gap: 8px; letter-spacing: 2px; }
.section-title .mark { display: inline-block; width: 4px; height: 18px; background: var(--accent-color); }
.link { color: var(--primary-color); }
</style>
