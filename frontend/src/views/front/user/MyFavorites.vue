<template>
  <div class="card-s14">
    <div class="title-bar">我的收藏</div>
    <div class="grid" v-loading="loading">
      <div v-for="g in list" :key="g.id" class="item" @click="router.push(`/goods/${g.id}`)">
        <el-image :src="getImageUrl(g.cover)" style="width:100%;height:160px" fit="cover" />
        <div class="info">
          <div class="title">{{ g.title }}</div>
          <div class="row">
            <span class="price-red">￥{{ g.price }}</span>
            <el-button size="small" link type="danger" @click.stop="remove(g)">取消收藏</el-button>
          </div>
        </div>
      </div>
    </div>
    <el-empty v-if="!loading && list.length === 0" description="您还没有收藏任何商品" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { favoriteApi } from '@/api/favorite'
import { getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const router = useRouter()
const list = ref([])
const loading = ref(false)

async function load() {
  loading.value = true
  try {
    const res = await favoriteApi.list()
    list.value = res.data || []
  } finally {
    loading.value = false
  }
}
async function remove(g) {
  await favoriteApi.remove(g.favorite_id)
  ElMessage.success('已取消收藏')
  load()
}
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.item {
  background: #fff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-medium);
  overflow: hidden;
  cursor: pointer;
}
.item:hover { border-color: var(--accent-color); box-shadow: var(--shadow-gold); }
.info { padding: 10px 12px; }
.title {
  font-size: 14px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  min-height: 40px;
}
.row { display: flex; justify-content: space-between; align-items: center; margin-top: 8px; }
</style>
