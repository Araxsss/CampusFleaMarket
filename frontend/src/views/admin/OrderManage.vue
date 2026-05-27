<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="filter.keyword" placeholder="订单号" clearable style="width:220px" />
      <el-select v-model="filter.status" clearable placeholder="状态" style="width:140px">
        <el-option label="待付款" value="待付款" />
        <el-option label="待发货" value="待发货" />
        <el-option label="待收货" value="待收货" />
        <el-option label="已完成" value="已完成" />
        <el-option label="已取消" value="已取消" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="order_no" label="订单号" width="170" />
      <el-table-column label="商品">
        <template #default="{row}">
          <div class="goods-cell">
            <el-image :src="getImageUrl(row.goods_cover)" style="width:48px;height:48px" fit="cover" />
            <span style="margin-left:8px">{{ row.goods_title }}</span>
          </div>
        </template>
      </el-table-column>
      <el-table-column label="金额" width="110">
        <template #default="{row}"><span class="price-red">￥{{ row.amount }}</span></template>
      </el-table-column>
      <el-table-column prop="buyer_name" label="买家" width="110" />
      <el-table-column prop="seller_name" label="卖家" width="110" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{row}"><el-tag>{{ row.status }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="下单时间" width="170" />
      <el-table-column label="操作" width="200" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDetail(row)">详情</el-button>
          <el-popconfirm title="确认删除该订单？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination
      background layout="prev, pager, next, total"
      :total="total" :page-size="filter.size" :current-page="filter.page"
      @current-change="onPage"
      style="margin-top:16px; justify-content:flex-end"
    />

    <el-dialog v-model="detailVisible" title="订单详情" width="640px">
      <div v-if="detail" class="o-detail">
        <div class="goods-row">
          <el-image :src="getImageUrl(detail.goods_cover)" style="width:84px;height:84px;border-radius:6px" fit="cover" />
          <div class="goods-info">
            <div class="t">{{ detail.goods_title }}</div>
            <div class="amt"><span class="price-red">￥{{ detail.amount }}</span></div>
          </div>
          <el-tag style="margin-left:auto">{{ detail.status }}</el-tag>
        </div>
        <el-descriptions :column="2" border style="margin-top:14px">
          <el-descriptions-item label="订单号" :span="2">{{ detail.order_no }}</el-descriptions-item>
          <el-descriptions-item label="买家">{{ detail.buyer_name }}</el-descriptions-item>
          <el-descriptions-item label="卖家">{{ detail.seller_name }}</el-descriptions-item>
          <el-descriptions-item label="收货地址" :span="2">{{ detail.address || '—' }}</el-descriptions-item>
          <el-descriptions-item label="买家备注" :span="2">{{ detail.remark || '—' }}</el-descriptions-item>
          <el-descriptions-item label="下单时间">{{ detail.create_time || '—' }}</el-descriptions-item>
          <el-descriptions-item label="付款时间">{{ detail.pay_time || '—' }}</el-descriptions-item>
          <el-descriptions-item label="完成时间" :span="2">{{ detail.finish_time || '—' }}</el-descriptions-item>
        </el-descriptions>
      </div>
      <template #footer><el-button type="primary" @click="detailVisible = false">关闭</el-button></template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { orderApi } from '@/api/order'
import { getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const filter = reactive({ keyword: '', status: '', page: 1, size: 10 })
const detailVisible = ref(false)
const detail = ref(null)
async function openDetail(row) {
  const res = await orderApi.detail(row.id)
  detail.value = res.data
  detailVisible.value = true
}

async function load() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    const res = await orderApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally { loading.value = false }
}
function search() { filter.page = 1; load() }
function reset() { filter.keyword = ''; filter.status = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
async function del(id) { await orderApi.delete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>

<style scoped>
.goods-cell { display: flex; align-items: center; }
.o-detail .goods-row { display: flex; align-items: center; gap: 14px; }
.o-detail .goods-info .t { font-size: 15px; color: var(--text-primary); margin-bottom: 6px; }
</style>
