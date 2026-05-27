<template>
  <div class="seller-dashboard card-s14">
    <div class="title-row">
      <div class="title-bar">卖家数据看板</div>
      <el-radio-group v-model="days" @change="load">
        <el-radio-button :value="7">近 7 天</el-radio-button>
        <el-radio-button :value="30">近 30 天</el-radio-button>
        <el-radio-button :value="60">近 60 天</el-radio-button>
      </el-radio-group>
    </div>
    <div class="metric-grid">
      <div class="metric">
        <div class="metric-icon"><el-icon><Goods /></el-icon></div>
        <div class="metric-body">
          <span>卖家商品数</span>
          <strong>{{ cards.goods_count }}</strong>
        </div>
      </div>
      <div class="metric">
        <div class="metric-icon"><el-icon><Document /></el-icon></div>
        <div class="metric-body">
          <span>有效订单数</span>
          <strong>{{ cards.order_count }}</strong>
        </div>
      </div>
      <div class="metric">
        <div class="metric-icon gold"><el-icon><Wallet /></el-icon></div>
        <div class="metric-body">
          <span>卖家总收入</span>
          <strong>￥{{ cards.amount_total }}</strong>
        </div>
      </div>
      <div class="metric">
        <div class="metric-icon"><el-icon><ChatDotSquare /></el-icon></div>
        <div class="metric-body">
          <span>卖家评价数</span>
          <strong>{{ cards.comment_count }}</strong>
        </div>
      </div>
    </div>
    <div class="chart-grid">
      <div class="chart-card">
        <div class="chart-title">每日销售趋势</div>
        <div ref="trendRef" class="chart"></div>
      </div>
      <div class="chart-card">
        <div class="chart-title">商品销售排行</div>
        <div ref="salesRef" class="chart"></div>
      </div>
    </div>
    <div class="chart-card">
      <div class="chart-title">浏览 / 收藏 / 库存统计</div>
      <el-table :data="interactionRank" stripe>
        <el-table-column prop="title" label="商品" min-width="220" show-overflow-tooltip />
        <el-table-column prop="view_count" label="浏览" width="90" align="center" />
        <el-table-column prop="favorite_count" label="收藏" width="90" align="center" />
        <el-table-column prop="stock" label="库存" width="90" align="center" />
        <el-table-column prop="status" label="状态" width="100" align="center" />
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import * as echarts from 'echarts'
import { analyticsApi } from '@/api/analytics'

const days = ref(30)
const cards = ref({ goods_count: 0, order_count: 0, amount_total: 0, comment_count: 0 })
const interactionRank = ref([])
const trendRef = ref()
const salesRef = ref()
let charts = []

function make(el) {
  const chart = echarts.init(el)
  charts.push(chart)
  return chart
}

async function load() {
  charts.forEach(chart => chart.dispose())
  charts = []
  const res = await analyticsApi.sellerDashboard(days.value)
  cards.value = res.data.cards
  interactionRank.value = res.data.interaction_rank || []
  await nextTick()
  make(trendRef.value).setOption({
    tooltip: { trigger: 'axis' },
    legend: {},
    grid: { left: 48, right: 36, top: 44, bottom: 36 },
    xAxis: { type: 'category', data: res.data.trend.dates },
    yAxis: [{ type: 'value', name: '订单' }, { type: 'value', name: '金额' }],
    series: [
      { name: '订单数', type: 'line', smooth: true, data: res.data.trend.counts, itemStyle: { color: '#7B2D3B' } },
      { name: '收入', type: 'bar', yAxisIndex: 1, data: res.data.trend.amounts, itemStyle: { color: '#C9A96E' } },
    ],
  })
  const rank = res.data.sales_rank || []
  make(salesRef.value).setOption({
    tooltip: { trigger: 'axis' },
    grid: { left: 140, right: 30, top: 30, bottom: 40 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', data: rank.map(item => item.title).reverse() },
    series: [{ type: 'bar', data: rank.map(item => item.sales_count).reverse(), itemStyle: { color: '#7B2D3B' } }],
  })
}

function resize() { charts.forEach(chart => chart.resize()) }
onMounted(() => { load(); window.addEventListener('resize', resize) })
onBeforeUnmount(() => { charts.forEach(chart => chart.dispose()); window.removeEventListener('resize', resize) })
</script>

<style scoped>
.title-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); }
.title-bar { font-size: 18px; font-weight: 700; letter-spacing: 2px; }
.metric-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 16px; }
.metric {
  display: flex;
  align-items: center;
  gap: 14px;
  background: #fff;
  border: 1px solid var(--border-color);
  border-radius: 10px;
  padding: 18px;
  box-shadow: var(--shadow-card);
}
.metric-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  background: var(--primary-light);
  color: var(--primary-color);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  flex-shrink: 0;
}
.metric-icon.gold { background: rgba(201, 169, 110, 0.2); color: #9E7F49; }
.metric-body span { display: block; color: var(--text-muted); font-size: 13px; }
.metric-body strong { display: block; margin-top: 6px; font-size: 24px; color: var(--primary-color); }
.chart-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
.chart-card { background: #fff; border: 1px solid var(--border-color); border-radius: 10px; padding: 16px; }
.chart-title { font-weight: 700; margin-bottom: 10px; color: var(--primary-color); }
.chart { width: 100%; height: 320px; }
</style>
