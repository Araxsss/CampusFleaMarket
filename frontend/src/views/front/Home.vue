<template>
  <div class="home-page">
    <!-- 首页轮播 -->
    <section class="home-carousel banner-frame">
      <el-carousel height="360px" indicator-position="outside">
        <el-carousel-item v-for="b in banners" :key="b.id">
          <div class="carousel-slide" :style="{ backgroundImage: `url(${getImageUrl(b.image)})` }">
            <div class="carousel-overlay">
              <div class="c-title">{{ b.title || '校园闲置 · 循环二手好物' }}</div>
              <div class="c-sub"> · 信任交易 · 真实图片</div>
              <router-link to="/goods" class="c-btn">立即逛逛 →</router-link>
            </div>
          </div>
        </el-carousel-item>
      </el-carousel>
    </section>

    <!-- 分类导航 -->
    <section class="cats card-s14 container-1160">
      <div class="section-head">
        <div class="section-title"><span class="mark"></span>商品分类导航</div>
        <router-link to="/goods" class="more">查看全部 →</router-link>
      </div>
      <div class="cats-grid">
        <router-link
          v-for="c in categories"
          :key="c.id"
          :to="`/goods?category_id=${c.id}`"
          class="cat-item"
        >
          <div class="cat-icon">
            <el-icon><Goods /></el-icon>
          </div>
          <div class="cat-name">{{ c.name }}</div>
        </router-link>
      </div>
    </section>

    <!-- 热门商品 -->
    <section class="hot-goods container-1160">
      <div class="section-head">
        <div class="section-title"><span class="mark"></span>热门闲置 · 校园精选</div>
        <router-link to="/goods" class="more">更多好物 →</router-link>
      </div>
      <div class="goods-grid">
        <div v-for="g in hot" :key="g.id" class="goods-card" @click="goDetail(g.id)">
          <div class="cover">
            <img :src="getImageUrl(g.cover)" :alt="g.title" />
            <span class="gold-badge corner">{{ g.condition }}</span>
          </div>
          <div class="info">
            <div class="title">{{ g.title }}</div>
            <div class="meta">
              <span>{{ g.category_name }}</span>
              <span>浏览 {{ g.view_count }}</span>
            </div>
            <div class="bottom">
              <span class="price-red"><span class="unit">￥</span>{{ g.price }}</span>
              <span v-if="g.original_price" class="origin">￥{{ g.original_price }}</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 最新闲置 -->
    <section class="latest-goods container-1160">
      <div class="section-head">
        <div class="section-title"><span class="mark"></span>最新闲置 · 实时上架</div>
        <router-link to="/goods" class="more">查看更多 →</router-link>
      </div>
      <div class="goods-grid">
        <div v-for="g in latest" :key="g.id" class="goods-card" @click="goDetail(g.id)">
          <div class="cover">
            <img :src="getImageUrl(g.cover)" :alt="g.title" />
            <span class="gold-badge corner">{{ g.condition }}</span>
          </div>
          <div class="info">
            <div class="title">{{ g.title }}</div>
            <div class="meta">
              <span>{{ g.category_name }}</span>
              <span>{{ g.create_time }}</span>
            </div>
            <div class="bottom">
              <span class="price-red"><span class="unit">￥</span>{{ g.price }}</span>
              <span v-if="g.original_price" class="origin">￥{{ g.original_price }}</span>
            </div>
          </div>
        </div>
      </div>
    </section>

  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { goodsApi } from '@/api/goods'
import { categoryApi } from '@/api/category'
import { bannerApi } from '@/api/banner'
import { getImageUrl } from '@/utils/image'

const router = useRouter()
const hot = ref([])
const latest = ref([])
const categories = ref([])
const banners = ref([])

async function loadAll() {
  try {
    const [g, l, c, b] = await Promise.all([
      goodsApi.hot(),
      goodsApi.latest(),
      categoryApi.list(),
      bannerApi.list({ position: 'home', status: 1 }),
    ])
    hot.value = g.data || []
    latest.value = l.data || []
    categories.value = c.data || []
    banners.value = (b.data && b.data.length) ? b.data : [{ id: 0, image: '/upload/banner_home1.jpg', title: '校园闲置 · 循环二手好物' }]
  } catch (_) {}
}

function goDetail(id) { router.push(`/goods/${id}`) }
onMounted(loadAll)
</script>

<style scoped>
.home-page { padding-bottom: 40px; }

.home-carousel {
  margin-bottom: 24px;
  width: 100%;
  border-left: 0;
  border-right: 0;
  border-radius: 0;
}
.carousel-slide {
  width: 100%; height: 100%;
  background-size: cover;
  background-position: center;
  position: relative;
  display: flex;
  align-items: center;
}
.carousel-overlay {
  background: linear-gradient(90deg, rgba(0,0,0,0.4) 0%, rgba(0,0,0,0.3) 70%, transparent 100%);
  color: #fff;
  padding: 40px 60px;
  width: 60%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.c-title { font-size: 32px; font-weight: 700; letter-spacing: 3px; color: var(--accent-color); }
.c-sub { margin-top: 12px; color: #EFEFEF; font-size: 14px; letter-spacing: 2px; }
.c-btn {
  margin-top: 24px;
  align-self: flex-start;
  background: var(--primary-color);
  color: #fff;
  padding: 10px 28px;
  border: 2px solid var(--accent-color);
  border-radius: 4px;
  letter-spacing: 2px;
}
.c-btn:hover { background: var(--primary-dark); color: var(--accent-color); }

.section-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}
.section-title {
  font-size: 20px;
  color: var(--text-primary);
  font-weight: 700;
  letter-spacing: 2px;
  display: flex;
  align-items: center;
  gap: 10px;
}
.section-title .mark {
  display: inline-block;
  width: 4px;
  height: 20px;
  background: var(--accent-color);
}
.more { color: var(--primary-color); font-size: 13px; }

.cats { margin-bottom: 28px; }
.cats-grid {
  display: grid;
  grid-template-columns: repeat(8, 1fr);
  gap: 12px;
}
.cat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 16px 6px;
  border-radius: var(--radius-medium);
  border: 1px solid var(--border-color);
  background: #fff;
  transition: .2s;
}
.cat-item:hover {
  border-color: var(--accent-color);
  box-shadow: var(--shadow-gold);
  transform: translateY(-3px);
}
.cat-icon {
  width: 44px; height: 44px;
  border-radius: 50%;
  background: var(--primary-light);
  color: var(--primary-color);
  display: flex; align-items: center; justify-content: center;
  font-size: 22px;
  margin-bottom: 8px;
}
.cat-name { font-size: 13px; color: var(--text-primary); letter-spacing: 1px; }

.hot-goods { margin-bottom: 36px; }
.latest-goods { margin-bottom: 36px; }
.goods-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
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
  box-shadow: var(--shadow-card);
  transform: translateY(-4px);
}
.cover {
  position: relative;
  height: 200px;
  background: #F5EDE8;
  overflow: hidden;
}
.cover img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cover .corner { position: absolute; top: 10px; left: 10px; }
.info { padding: 12px 14px; }
.title {
  font-size: 15px;
  color: var(--text-primary);
  line-height: 1.4;
  min-height: 42px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.meta {
  color: var(--text-muted);
  font-size: 12px;
  margin: 8px 0;
  display: flex;
  justify-content: space-between;
}
.bottom { display: flex; align-items: baseline; gap: 10px; }
.origin { color: var(--text-muted); text-decoration: line-through; font-size: 12px; }

</style>
