<template>
  <div class="detail-page container-1160" v-loading="loading">
    <!-- 详情页 Banner -->
    <section class="detail-banner banner-frame">
      <img :src="getImageUrl(banner?.image || '/upload/banner_detail.jpg')" alt="" />
      <div class="banner-overlay">
        <h3>商品详情</h3>
        <p>真实图片 · 面交优先 · 校园内配送</p>
      </div>
    </section>

    <section class="detail-main card-s14" v-if="goods.id">
      <div class="left">
        <el-image :src="getImageUrl(mainImage)" class="big-image" fit="cover" />
        <div class="thumbs">
          <img
            v-for="(img, i) in imageList"
            :key="i"
            :src="getImageUrl(img)"
            :class="{ active: img === mainImage }"
            @click="mainImage = img"
          />
        </div>
      </div>
      <div class="right">
        <div class="title-bar">
          <h1>{{ goods.title }}</h1>
          <span class="gold-badge">{{ goods.condition }}</span>
        </div>
        <div class="price-box">
          <span class="now"><span class="unit">￥</span>{{ goods.price }}</span>
          <span v-if="goods.original_price" class="origin">原价￥{{ goods.original_price }}</span>
        </div>
        <el-descriptions :column="2" border class="desc">
          <el-descriptions-item label="商品分类">{{ goods.category_name }}</el-descriptions-item>
          <el-descriptions-item label="库存">{{ goods.stock }}</el-descriptions-item>
          <el-descriptions-item label="卖家">{{ goods.seller_name }}</el-descriptions-item>
          <el-descriptions-item label="浏览">{{ goods.view_count }} 次</el-descriptions-item>
          <el-descriptions-item label="收藏">{{ goods.favorite_count }} 人</el-descriptions-item>
          <el-descriptions-item label="发布时间">{{ goods.create_time }}</el-descriptions-item>
        </el-descriptions>
        <div class="actions">
          <el-button type="primary" size="large" :disabled="isOwnGoods" @click="buy">
            <el-icon><ShoppingCart /></el-icon> 立即购买
          </el-button>
          <el-button size="large" :disabled="isOwnGoods" @click="fav">
            <el-icon><Star /></el-icon> 加入收藏
          </el-button>
          <el-button size="large" :disabled="isOwnGoods" @click="contactSeller">
            <el-icon><Message /></el-icon> 联系卖家
          </el-button>
        </div>
        <div v-if="isOwnGoods" class="tip-own">这是你发布的商品，不能购买或收藏。</div>
      </div>
    </section>

    <section class="description card-s14" v-if="goods.description">
      <div class="section-title"><span class="mark"></span>商品描述</div>
      <div class="rich-desc" v-html="goods.description"></div>
    </section>

    <section class="comment-area card-s14">
      <div class="section-title"><span class="mark"></span>商品评价（{{ comments.length }}）</div>
      <div v-if="comments.length === 0" class="empty">暂无评价</div>
      <div v-for="c in comments" :key="c.id" class="comment-item">
        <div class="head">
          <el-avatar :src="getImageUrl(c.user_avatar)" size="small" />
          <span class="name">{{ c.user_name }}</span>
          <el-rate :model-value="c.rating" disabled size="small" />
          <span class="time">{{ c.create_time }}</span>
        </div>
        <div class="content">{{ c.content }}</div>
        <div v-if="c.reply" class="reply">卖家回复：{{ c.reply }}</div>
      </div>
    </section>

    <!-- 购买确认 -->
    <el-dialog v-model="buyDialog" title="确认购买" width="460px">
      <el-form label-width="90px">
        <el-form-item label="商品">{{ goods.title }}</el-form-item>
        <el-form-item label="金额"><span class="price-red">￥{{ goods.price }}</span></el-form-item>
        <el-form-item label="收货地址">
          <el-input v-model="buyForm.address" placeholder="请输入宿舍楼栋或自提点" />
        </el-form-item>
        <el-form-item label="买家备注">
          <el-input v-model="buyForm.remark" type="textarea" :rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="buyDialog = false">取消</el-button>
        <el-button type="primary" @click="confirmBuy">确认下单</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="payDialog" title="订单支付" width="460px">
      <div class="pay-head">请确认支付金额</div>
      <div class="pay-amount">￥{{ goods.price }}</div>
      <div class="pay-method-title">选择支付方式</div>
      <div class="pay-methods">
        <button
          type="button"
          class="pay-method"
          :class="{ active: payMethod === 'wechat' }"
          @click="payMethod = 'wechat'"
        >
          <span class="pay-icon wechat">微</span>
          <span>微信支付</span>
        </button>
        <button
          type="button"
          class="pay-method"
          :class="{ active: payMethod === 'alipay' }"
          @click="payMethod = 'alipay'"
        >
          <span class="pay-icon alipay">支</span>
          <span>支付宝</span>
        </button>
      </div>
      <template #footer>
        <el-button @click="payDialog = false">取消</el-button>
        <el-button type="primary" @click="confirmPay">确认支付</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { goodsApi } from '@/api/goods'
import { commentApi } from '@/api/comment'
import { bannerApi } from '@/api/banner'
import { favoriteApi } from '@/api/favorite'
import { orderApi } from '@/api/order'
import { chatApi } from '@/api/chat'
import { getImageUrl } from '@/utils/image'
import { useUserStore } from '@/store/user'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const goods = ref({})
const comments = ref([])
const banner = ref(null)
const mainImage = ref('')
const buyDialog = ref(false)
const payDialog = ref(false)
const buyForm = reactive({ address: '', remark: '' })
const payMethod = ref('wechat')
const isOwnGoods = computed(() => Number(goods.value?.seller_id) === Number(userStore.userInfo?.id))

const imageList = computed(() => {
  const list = goods.value.image_list || []
  if (goods.value.cover && !list.includes(goods.value.cover)) return [goods.value.cover, ...list]
  return list.length ? list : [goods.value.cover]
})

async function load() {
  loading.value = true
  try {
    const id = route.params.id
    const [g, c, b] = await Promise.all([
      goodsApi.detail(id),
      commentApi.list({ goods_id: id, status: 1, page: 1, size: 50 }),
      bannerApi.list({ position: 'detail', status: 1 }),
    ])
    goods.value = g.data
    mainImage.value = g.data.cover
    comments.value = c.data.records || []
    banner.value = (b.data || [])[0]
  } finally {
    loading.value = false
  }
}
function buy() {
  if (!userStore.token || userStore.role !== 'user') {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }
  if (isOwnGoods.value) return ElMessage.warning('不能购买自己发布的商品')
  buyForm.address = ''
  buyForm.remark = ''
  buyDialog.value = true
}
async function confirmBuy() {
  if (!buyForm.address) return ElMessage.warning('请填写收货地址')
  buyDialog.value = false
  payMethod.value = 'wechat'
  payDialog.value = true
}
async function confirmPay() {
  const createRes = await orderApi.create({ goods_id: goods.value.id, address: buyForm.address, remark: buyForm.remark })
  const orderId = createRes?.data?.id
  if (!orderId) {
    ElMessage.error('创建订单失败，请重试')
    return
  }
  await orderApi.pay(orderId)
  ElMessage.success(`${payMethod.value === 'wechat' ? '微信支付' : '支付宝'}支付成功`)
  payDialog.value = false
  router.push('/user/my-orders')
}
async function fav() {
  if (!userStore.token || userStore.role !== 'user') {
    ElMessage.warning('请先登录')
    return router.push('/login')
  }
  if (isOwnGoods.value) return ElMessage.warning('不能收藏自己发布的商品')
  try {
    await favoriteApi.add({ goods_id: goods.value.id })
    ElMessage.success('收藏成功')
    goods.value.favorite_count = (goods.value.favorite_count || 0) + 1
  } catch (_) {}
}
async function contactSeller() {
  if (!userStore.token || userStore.role !== 'user') {
    ElMessage.warning('请先登录')
    return router.push('/login')
  }
  if (isOwnGoods.value) return ElMessage.warning('不能和自己建立会话')
  const res = await chatApi.createConversation({ goods_id: goods.value.id })
  router.push(`/user/chat?conversation=${res.data.id}`)
}
onMounted(load)
</script>

<style scoped>
.detail-page { padding-bottom: 40px; }
.detail-banner {
  position: relative;
  height: 120px;
  margin-bottom: 20px;
  overflow: hidden;
  width: 100%;
  margin-left: 0;
  border-left: 0;
  border-right: 0;
  border-radius: 0;
}
.detail-banner img { width: 100%; height: 100%; object-fit: cover; }
.banner-overlay {
  position: absolute; inset: 0;
  background: linear-gradient(90deg, rgba(0,0,0,0.4), rgba(0,0,0,0.35));
  color: #fff; display: flex; flex-direction: column; justify-content: center;
  padding: 0 40px;
}
.banner-overlay h3 { margin: 0; color: var(--accent-color); font-size: 22px; letter-spacing: 3px; }
.banner-overlay p { margin: 4px 0 0; color: #EFEFEF; font-size: 13px; }

.detail-main {
  display: grid;
  grid-template-columns: 400px 1fr;
  gap: 30px;
  margin-bottom: 24px;
}
.big-image {
  width: 100%; height: 400px;
  border-radius: var(--radius-medium);
  border: 2px solid var(--accent-color);
}
.thumbs {
  display: flex;
  gap: 8px;
  margin-top: 10px;
}
.thumbs img {
  width: 64px; height: 64px;
  object-fit: cover;
  border: 2px solid transparent;
  border-radius: 4px;
  cursor: pointer;
}
.thumbs img.active { border-color: var(--accent-color); }

.title-bar { display: flex; align-items: center; gap: 12px; }
.title-bar h1 { font-size: 22px; margin: 0; letter-spacing: 1px; }
.price-box {
  margin: 20px 0;
  padding: 18px 20px;
  background: var(--primary-light);
  border-left: 4px solid var(--accent-color);
  border-radius: var(--radius-small);
}
.price-box .now { color: var(--primary-color); font-size: 32px; font-weight: 700; }
.price-box .now .unit { font-size: 18px; }
.price-box .origin { color: var(--text-muted); text-decoration: line-through; margin-left: 12px; }
.desc { margin-bottom: 20px; }
.actions { display: flex; gap: 14px; }

.description pre {
  font-family: inherit;
  white-space: pre-wrap;
  line-height: 1.8;
  color: var(--text-primary);
}
.rich-desc {
  line-height: 1.8;
  color: var(--text-primary);
}
.rich-desc :deep(img) {
  max-width: 100%;
}
.tip-own {
  margin-top: 10px;
  color: var(--el-color-warning);
}
.section-title {
  font-size: 16px;
  font-weight: 700;
  margin-bottom: 16px;
  display: flex; align-items: center; gap: 8px;
}
.section-title .mark { display: inline-block; width: 4px; height: 18px; background: var(--accent-color); }

.comment-area { margin-top: 20px; }
.comment-item {
  padding: 16px 0;
  border-bottom: 1px dashed var(--border-color);
}
.comment-item .head {
  display: flex; align-items: center; gap: 10px;
}
.comment-item .name { font-weight: 600; color: var(--text-primary); }
.comment-item .time { color: var(--text-muted); font-size: 12px; margin-left: auto; }
.comment-item .content { margin: 8px 0; color: var(--text-primary); }
.comment-item .reply {
  background: var(--accent-light);
  border-left: 3px solid var(--accent-color);
  padding: 8px 12px;
  color: var(--primary-dark);
  font-size: 13px;
}
.empty { text-align: center; padding: 30px; color: var(--text-muted); }

.pay-head {
  color: var(--text-secondary);
  font-size: 13px;
}
.pay-amount {
  margin-top: 6px;
  color: #E53935;
  font-size: 30px;
  font-weight: 700;
}
.pay-method-title {
  margin: 18px 0 10px;
  color: var(--text-primary);
  font-size: 14px;
  font-weight: 600;
}
.pay-methods {
  display: flex;
  gap: 12px;
}
.pay-method {
  flex: 1;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  background: #fff;
  color: var(--text-primary);
  padding: 10px 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
}
.pay-method.active {
  border-color: var(--primary-color);
  box-shadow: 0 0 0 2px rgba(53, 100, 232, 0.12);
}
.pay-icon {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  color: #fff;
  font-size: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
.pay-icon.wechat { background: #07C160; }
.pay-icon.alipay { background: #1677FF; }
</style>
