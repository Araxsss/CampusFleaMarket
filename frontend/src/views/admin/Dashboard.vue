<template>
  <div class="dashboard">
    <div class="stat-row">
      <div class="stat-card">
        <div class="ico ico-1"><el-icon><User /></el-icon></div>
        <div class="meta">
          <div class="n">{{ stat.user_total || 0 }}</div>
          <div class="l">注册用户</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="ico ico-2"><el-icon><Goods /></el-icon></div>
        <div class="meta">
          <div class="n">{{ stat.goods_total || 0 }}</div>
          <div class="l">发布商品</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="ico ico-3"><el-icon><Tickets /></el-icon></div>
        <div class="meta">
          <div class="n">{{ stat.order_total || 0 }}</div>
          <div class="l">订单总数</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="ico ico-4"><el-icon><Wallet /></el-icon></div>
        <div class="meta">
          <div class="n">￥{{ (stat.amount_total || 0).toFixed(2) }}</div>
          <div class="l">成交总额</div>
        </div>
      </div>
      <div class="stat-card">
        <div class="ico ico-5"><el-icon><DataLine /></el-icon></div>
        <div class="meta">
          <div class="n">{{ stat.active_users || 0 }}</div>
          <div class="l">7日活跃用户</div>
        </div>
      </div>
    </div>

    <div class="chart-row">
      <div class="chart-card">
        <div class="card-title">近 30 日订单趋势</div>
        <div ref="trendRef" class="chart"></div>
      </div>
      <div class="chart-card">
        <div class="card-title">订单状态分布</div>
        <div ref="statusRef" class="chart"></div>
      </div>
    </div>
    <div class="chart-row">
      <div class="chart-card">
        <div class="card-title">分类热度排行</div>
        <div ref="categoryRef" class="chart"></div>
      </div>
      <div class="chart-card">
        <div class="card-title">近 7 日活跃用户</div>
        <div ref="activeRef" class="chart"></div>
      </div>
    </div>

    <div class="chart-card">
      <div class="card-title">商品浏览 Top 10</div>
      <el-table :data="goodsRank" stripe>
        <el-table-column type="index" label="#" width="60" />
        <el-table-column prop="title" label="商品" />
        <el-table-column prop="view_count" label="浏览" width="110" />
        <el-table-column prop="favorite_count" label="收藏" width="110" />
        <el-table-column prop="price" label="价格" width="110">
          <template #default="{row}"><span class="price-red">￥{{ row.price }}</span></template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick, onBeforeUnmount } from 'vue'
import * as echarts from 'echarts'
import { analyticsApi } from '@/api/analytics'

const stat = ref({})
const goodsRank = ref([])
const trendRef = ref()
const statusRef = ref()
const categoryRef = ref()
const activeRef = ref()
let charts = []
const color = '#7B2D3B'
const gold = '#C9A96E'

function make(el) {
  const c = echarts.init(el)
  charts.push(c)
  return c
}

async function load() {
  const [ov, trend, st, cat, act, rank] = await Promise.all([
    analyticsApi.overview(),
    analyticsApi.orderTrend(30),
    analyticsApi.orderStatus(),
    analyticsApi.categoryRank(),
    analyticsApi.userActive(),
    analyticsApi.goodsRank(),
  ])
  stat.value = ov.data
  goodsRank.value = rank.data
  const categoryRankData = [...(cat.data || [])].sort((a, b) => (b.value || 0) - (a.value || 0))
  await nextTick()

  make(trendRef.value).setOption({
    color: [color, gold],
    tooltip: { trigger: 'axis' },
    legend: { data: ['订单数', '金额'] },
    grid: { left: 40, right: 50, top: 40, bottom: 30 },
    xAxis: { type: 'category', data: trend.data.dates },
    yAxis: [{ type: 'value', name: '订单' }, { type: 'value', name: '金额' }],
    series: [
      { name: '订单数', type: 'bar', data: trend.data.counts, itemStyle: { color } },
      { name: '金额', type: 'line', yAxisIndex: 1, smooth: true, data: trend.data.amounts, itemStyle: { color: gold } },
    ],
  })

  make(statusRef.value).setOption({
    color: [color, '#9A4A58', '#C9A96E', '#9E7F49', '#B77782'],
    tooltip: { trigger: 'item' },
    legend: { orient: 'vertical', right: 10, top: 'middle' },
    series: [{
      type: 'pie', radius: ['45%', '70%'], center: ['38%', '50%'],
      data: st.data, label: { formatter: '{b}: {c}' },
    }],
  })

  make(categoryRef.value).setOption({
    color: [gold],
    tooltip: { trigger: 'axis' },
    grid: { left: 80, right: 30, top: 30, bottom: 30 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', inverse: true, data: categoryRankData.map(d => d.name) },
    series: [{ type: 'bar', data: categoryRankData.map(d => d.value), itemStyle: { color: gold } }],
  })

  make(activeRef.value).setOption({
    color: [color],
    tooltip: { trigger: 'axis' },
    grid: { left: 40, right: 30, top: 30, bottom: 30 },
    xAxis: { type: 'category', data: act.data.dates },
    yAxis: { type: 'value' },
    series: [{ type: 'line', smooth: true, areaStyle: { color: 'rgba(124,45,59,0.2)' }, data: act.data.counts, itemStyle: { color } }],
  })

  window.addEventListener('resize', resize)
}
function resize() { charts.forEach(c => c.resize()) }
onMounted(load)
onBeforeUnmount(() => {
  window.removeEventListener('resize', resize)
  charts.forEach(c => c.dispose())
})
</script>

<style scoped>
.dashboard { display: flex; flex-direction: column; gap: 20px; }
.stat-row {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 16px;
}
.stat-card {
  background: #fff;
  border-radius: var(--radius-medium);
  padding: 18px 20px;
  box-shadow: var(--shadow-card);
  display: flex;
  align-items: center;
  gap: 14px;
}
.stat-card .ico {
  width: 52px;
  height: 52px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 26px;
  flex-shrink: 0;
}
.stat-card .ico-1 { background: linear-gradient(135deg, #7B2D3B, #9A4A58); }
.stat-card .ico-2 { background: linear-gradient(135deg, #C9A96E, #9E7F49); }
.stat-card .ico-3 { background: linear-gradient(135deg, #4A6FA5, #2E4A75); }
.stat-card .ico-4 { background: linear-gradient(135deg, #C0392B, #8E2A1F); }
.stat-card .ico-5 { background: linear-gradient(135deg, #1ABC9C, #117864); }
.stat-card .meta { flex: 1; min-width: 0; }
.stat-card .n {
  font-size: 26px;
  color: var(--primary-color);
  font-weight: 700;
  letter-spacing: 1px;
  line-height: 1.1;
}
.stat-card .l {
  margin-top: 6px;
  color: var(--text-secondary);
  font-size: 13px;
  letter-spacing: 2px;
}
.chart-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
.chart-card {
  background: #fff;
  border-radius: var(--radius-medium);
  padding: 20px;
  box-shadow: var(--shadow-card);
}
.card-title {
  font-size: 15px;
  font-weight: 700;
  letter-spacing: 2px;
  color: var(--primary-color);
  padding-bottom: 10px;
  border-bottom: 2px solid var(--accent-color);
  margin-bottom: 14px;
}
.chart { width: 100%; height: 300px; }
</style>
