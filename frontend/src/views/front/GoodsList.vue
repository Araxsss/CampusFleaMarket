<template>
  <div class="goods-list-page container-1160">
    <!-- 列表页 Banner -->
    <section class="list-banner banner-frame">
      <img :src="getImageUrl(banner?.image || '/upload/banner_list.jpg')" alt="banner" />
      <div class="banner-overlay">
        <h2>全部闲置商品</h2>
        <p>真实校园卖家 · 信任交易 · 绿色循环</p>
      </div>
    </section>

    <!-- 筛选区 -->
    <section class="filter-bar card-s14">
      <el-form inline :model="filter" @submit.prevent>
        <el-form-item label="分类">
          <el-select v-model="filter.category_id" clearable placeholder="全部分类" style="width:160px">
            <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="String(c.id)" />
          </el-select>
        </el-form-item>
        <el-form-item label="价格">
          <el-input v-model="filter.min_price" placeholder="最低" style="width:100px" clearable /> -
          <el-input v-model="filter.max_price" placeholder="最高" style="width:100px" clearable />
        </el-form-item>
        <el-form-item label="关键词">
          <el-input v-model="filter.keyword" placeholder="请输入商品名称" clearable style="width:240px" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="search">
            <el-icon><Search /></el-icon> 搜索
          </el-button>
          <el-button @click="reset">重置</el-button>
        </el-form-item>
      </el-form>
    </section>

    <!-- 商品列表 -->
    <section class="goods-grid" v-loading="loading">
      <div v-for="g in list" :key="g.id" class="goods-card" @click="router.push(`/goods/${g.id}`)">
        <div class="cover">
          <img :src="getImageUrl(g.cover)" :alt="g.title" />
          <span class="gold-badge corner">{{ g.condition }}</span>
        </div>
        <div class="info">
          <div class="title">{{ g.title }}</div>
          <div class="meta">
            <span>{{ g.category_name }}</span>
            <span>{{ g.seller_name }}</span>
          </div>
          <div class="bottom">
            <span class="price-red"><span class="unit">￥</span>{{ g.price }}</span>
            <span class="fav"><el-icon><Star /></el-icon> {{ g.favorite_count }}</span>
          </div>
        </div>
      </div>
      <el-empty v-if="!loading && list.length === 0" description="暂无符合条件的商品" />
    </section>

    <el-pagination
      class="pagination"
      background
      layout="prev, pager, next, total"
      :total="total"
      :page-size="filter.size"
      :current-page="filter.page"
      @current-change="onPage"
    />
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { goodsApi } from '@/api/goods'
import { categoryApi } from '@/api/category'
import { bannerApi } from '@/api/banner'
import { getImageUrl } from '@/utils/image'

const route = useRoute()
const router = useRouter()
const list = ref([])
const total = ref(0)
const loading = ref(false)
const categories = ref([])
const banner = ref(null)

const filter = reactive({
  keyword: '',
  category_id: '',
  min_price: '',
  max_price: '',
  status: '上架',
  page: 1,
  size: 12,
})

function normalizeCategoryId(value) {
  return value === undefined || value === null || value === '' ? '' : String(value)
}

async function loadList() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    if (params.category_id !== undefined) params.category_id = Number(params.category_id)
    const res = await goodsApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally {
    loading.value = false
  }
}
function search() { filter.page = 1; loadList() }
function reset() {
  filter.keyword = ''
  filter.category_id = ''
  filter.min_price = ''
  filter.max_price = ''
  filter.page = 1
  router.replace({ query: {} })
  loadList()
}
function onPage(p) { filter.page = p; loadList() }

watch(() => route.query.category_id, (v) => {
  filter.category_id = normalizeCategoryId(v)
  loadList()
})

onMounted(async () => {
  if (route.query.category_id) filter.category_id = normalizeCategoryId(route.query.category_id)
  const [c, b] = await Promise.all([
    categoryApi.list(),
    bannerApi.list({ position: 'list', status: 1 }),
  ])
  categories.value = c.data || []
  banner.value = (b.data || [])[0]
  loadList()
})
</script>

<style scoped>
.goods-list-page { padding-bottom: 40px; }
.list-banner {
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
.list-banner img { width: 100%; height: 100%; object-fit: cover; display: block; }
.banner-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,0.4), rgba(0,0,0,0.35));
  display: flex;
  flex-direction: column;
  justify-content: center;
  color: #fff;
  padding: 0 60px;
}
.banner-overlay h2 {
  color: var(--accent-color);
  font-size: 28px;
  letter-spacing: 4px;
  margin: 0 0 8px;
}
.banner-overlay p { color: #EFEFEF; letter-spacing: 2px; margin: 0; }

.filter-bar { margin-bottom: 20px; }

.goods-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
  min-height: 300px;
}
.goods-card {
  background: #fff;
  border-radius: var(--radius-medium);
  border: 1px solid var(--border-color);
  overflow: hidden;
  cursor: pointer;
  transition: .2s;
}
.goods-card:hover {
  border-color: var(--accent-color);
  box-shadow: var(--shadow-gold);
  transform: translateY(-3px);
}
.cover {
  position: relative;
  height: 200px;
  background: #F5EDE8;
}
.cover img { width: 100%; height: 100%; object-fit: cover; }
.corner { position: absolute; top: 10px; left: 10px; }
.info { padding: 12px 14px; }
.title {
  font-size: 15px;
  min-height: 44px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.meta {
  color: var(--text-muted);
  font-size: 12px;
  display: flex;
  justify-content: space-between;
  margin: 8px 0;
}
.bottom {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.fav { color: var(--primary-color); font-size: 12px; display: inline-flex; gap: 3px; align-items: center; }
.pagination { margin-top: 30px; text-align: center; justify-content: center; }
</style>
