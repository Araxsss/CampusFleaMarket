<template>
  <div class="card-s14">
    <div class="title-bar">我的订单</div>
    <el-radio-group v-model="perspective" class="persp-bar" @change="load">
      <el-radio-button label="buyer">我买到的</el-radio-button>
      <el-radio-button label="seller">我卖出的</el-radio-button>
    </el-radio-group>
    <el-tabs v-model="activeStatus" @tab-change="load">
      <el-tab-pane label="全部" name="" />
      <el-tab-pane label="待付款" name="待付款" />
      <el-tab-pane label="待发货" name="待发货" />
      <el-tab-pane label="待收货" name="待收货" />
      <el-tab-pane label="已完成" name="已完成" />
      <el-tab-pane label="已取消" name="已取消" />
    </el-tabs>
    <div class="orders-table-wrap">
      <el-table :data="list" stripe v-loading="loading">
      <el-table-column prop="order_no" label="订单号" width="170" show-overflow-tooltip />
      <el-table-column label="商品" min-width="280">
        <template #default="{row}">
          <div class="goods-cell">
            <el-image :src="getImageUrl(row.goods_cover)" class="goods-cover" fit="cover" />
            <span class="goods-title">{{ row.goods_title }}</span>
          </div>
        </template>
      </el-table-column>
      <el-table-column prop="amount" label="金额" width="110" align="center">
        <template #default="{row}"><span class="price-red">￥{{ row.amount }}</span></template>
      </el-table-column>
      <el-table-column :label="counterpartyTitle" width="110" align="center" show-overflow-tooltip>
        <template #default="{row}">{{ counterpartyName(row) }}</template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="110" align="center">
        <template #default="{row}"><el-tag>{{ row.status }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="下单时间" width="180" show-overflow-tooltip />
      <el-table-column label="操作" width="190" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="showDetail(row)">详情</el-button>
          <el-button size="small" @click="contact(row)">联系对方</el-button>
          <template v-if="perspective === 'buyer'">
            <el-button v-if="row.status === '待付款'" size="small" type="primary" @click="pay(row)">付款</el-button>
            <el-button v-if="row.status === '待付款'" size="small" @click="cancel(row)">取消</el-button>
            <el-button v-if="row.status === '待收货'" size="small" type="primary" @click="confirm(row)">确认收货</el-button>
            <el-button v-if="row.status === '已完成' && !row.has_commented" size="small" @click="review(row)">评价</el-button>
            <el-button v-if="row.status === '已完成' && row.has_commented" size="small" disabled>已评价</el-button>
          </template>
          <template v-else>
            <el-button v-if="row.status === '待发货'" size="small" type="primary" @click="deliver(row)">发货</el-button>
          </template>
        </template>
      </el-table-column>
    </el-table>
    </div>
    <el-dialog v-model="reviewDialog" title="发表评价" width="420px">
      <el-form :model="reviewForm" label-width="80px">
        <el-form-item label="评分"><el-rate v-model="reviewForm.rating" /></el-form-item>
        <el-form-item label="评价">
          <el-input v-model="reviewForm.content" type="textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reviewDialog = false">取消</el-button>
        <el-button type="primary" @click="submitReview">提交</el-button>
      </template>
    </el-dialog>
    <el-dialog v-model="detailDialog" title="订单详情" width="560px">
      <el-descriptions v-if="orderDetail.id" :column="1" border>
        <el-descriptions-item label="订单号">{{ orderDetail.order_no }}</el-descriptions-item>
        <el-descriptions-item label="商品">{{ orderDetail.goods_title }}</el-descriptions-item>
        <el-descriptions-item label="金额">￥{{ orderDetail.amount }}</el-descriptions-item>
        <el-descriptions-item label="买家">{{ orderDetail.buyer_name }}</el-descriptions-item>
        <el-descriptions-item label="卖家">{{ orderDetail.seller_name }}</el-descriptions-item>
        <el-descriptions-item label="收货地址">{{ orderDetail.address || '-' }}</el-descriptions-item>
        <el-descriptions-item label="备注">{{ orderDetail.remark || '-' }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ orderDetail.status }}</el-descriptions-item>
        <el-descriptions-item label="下单时间">{{ orderDetail.create_time }}</el-descriptions-item>
        <el-descriptions-item label="支付时间">{{ orderDetail.pay_time || '-' }}</el-descriptions-item>
        <el-descriptions-item label="完成时间">{{ orderDetail.finish_time || '-' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { orderApi } from '@/api/order'
import { commentApi } from '@/api/comment'
import { chatApi } from '@/api/chat'
import { getImageUrl } from '@/utils/image'
import { ElMessage, ElMessageBox } from 'element-plus'

const router = useRouter()
const list = ref([])
const loading = ref(false)
const activeStatus = ref('')
const perspective = ref('buyer')
const reviewDialog = ref(false)
const detailDialog = ref(false)
const orderDetail = ref({})
const reviewForm = reactive({ order_id: 0, goods_id: 0, rating: 5, content: '' })

const counterpartyTitle = computed(() => (perspective.value === 'buyer' ? '卖家' : '买家'))
function counterpartyName(row) {
  return perspective.value === 'buyer' ? row.seller_name : row.buyer_name
}

async function load() {
  loading.value = true
  try {
    const params = { perspective: perspective.value, size: 50 }
    if (activeStatus.value) params.status = activeStatus.value
    const res = await orderApi.list(params)
    list.value = res.data.records || []
  } finally {
    loading.value = false
  }
}
async function pay(row) {
  await ElMessageBox.confirm(`确认支付 ￥${row.amount}？`, '支付确认')
  await orderApi.pay(row.id)
  ElMessage.success('支付成功')
  load()
}
async function cancel(row) {
  await ElMessageBox.confirm('确认取消该订单？', '取消订单', { type: 'warning' })
  await orderApi.cancel(row.id)
  ElMessage.success('已取消')
  load()
}
async function confirm(row) {
  await ElMessageBox.confirm('确认已收到商品？', '确认收货')
  await orderApi.confirm(row.id)
  ElMessage.success('已确认收货')
  load()
}
async function deliver(row) {
  await ElMessageBox.confirm('确认已向买家发货？', '发货确认')
  await orderApi.deliver(row.id)
  ElMessage.success('已标记发货')
  load()
}
function review(row) {
  reviewForm.order_id = row.id
  reviewForm.goods_id = row.goods_id
  reviewForm.rating = 5
  reviewForm.content = ''
  reviewDialog.value = true
}
async function submitReview() {
  await commentApi.create({
    order_id: reviewForm.order_id,
    goods_id: reviewForm.goods_id,
    rating: reviewForm.rating,
    content: reviewForm.content,
  })
  ElMessage.success('评价成功')
  reviewDialog.value = false
}
async function showDetail(row) {
  const res = await orderApi.detail(row.id)
  orderDetail.value = res.data || {}
  detailDialog.value = true
}
async function contact(row) {
  const payload = { goods_id: row.goods_id }
  if (perspective.value === 'seller') payload.target_user_id = row.buyer_id
  const res = await chatApi.createConversation(payload)
  router.push(`/user/chat?conversation=${res.data.id}`)
}
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.persp-bar { margin-bottom: 16px; }
.orders-table-wrap { width: 100%; overflow-x: auto; }
.goods-cell { display: flex; align-items: center; min-height: 56px; }
.goods-cover { width: 50px; height: 50px; margin-right: 8px; border-radius: 4px; flex-shrink: 0; }
.goods-title {
  flex: 1;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
</style>
