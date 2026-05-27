<template>
  <div class="statistics">
    <div class="filter-bar admin-table-card">
      <span style="color:var(--primary-color); font-weight:700; letter-spacing:2px; margin-right:16px">交易数据统计分析</span>
      <el-radio-group v-model="days" @change="load">
        <el-radio-button :value="7">近 7 天</el-radio-button>
        <el-radio-button :value="15">近 15 天</el-radio-button>
        <el-radio-button :value="30">近 30 天</el-radio-button>
        <el-radio-button :value="60">近 60 天</el-radio-button>
      </el-radio-group>
    </div>
    <div class="row">
      <div class="card">
        <div class="card-title">订单数与交易金额趋势</div>
        <div ref="trendRef" class="chart"></div>
      </div>
    </div>
    <div class="row two">
      <div class="card">
        <div class="card-title">分类发布热度</div>
        <div ref="catRef" class="chart"></div>
      </div>
      <div class="card">
        <div class="card-title">订单状态分布</div>
        <div ref="statusRef" class="chart"></div>
      </div>
    </div>
    <div class="row">
      <div class="card">
        <div class="card-title">商品浏览 Top 10</div>
        <div ref="rankRef" class="chart"></div>
      </div>
    </div>
    <div class="row two">
      <div class="card">
        <div class="card-title">平台关键词词云</div>
        <div ref="wordRef" class="chart"></div>
      </div>
      <div class="card">
        <div class="card-title">校园论坛发帖趋势</div>
        <div ref="forumTrendRef" class="chart"></div>
      </div>
    </div>
    <div class="row two">
      <div class="card">
        <div class="card-title">论坛类型分布</div>
        <div ref="forumTypeRef" class="chart"></div>
      </div>
      <div class="card">
        <div class="card-title">商品互动排行</div>
        <div ref="interactionRef" class="chart"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick, onBeforeUnmount } from 'vue'
import * as echarts from 'echarts'
import 'echarts-wordcloud'
import { analyticsApi } from '@/api/analytics'

const days = ref(30)
const trendRef = ref()
const catRef = ref()
const statusRef = ref()
const rankRef = ref()
const wordRef = ref()
const forumTrendRef = ref()
const forumTypeRef = ref()
const interactionRef = ref()
let charts = []
const color = '#7B2D3B'
const gold = '#C9A96E'
function make(el) { const c = echarts.init(el); charts.push(c); return c }

async function load() {
  charts.forEach(c => c.dispose())
  charts = []
  const [trend, cat, st, rank, words, forum] = await Promise.all([
    analyticsApi.orderTrend(days.value),
    analyticsApi.categoryRank(),
    analyticsApi.orderStatus(),
    analyticsApi.goodsRank(),
    analyticsApi.goodsWordCloud(),
    analyticsApi.forumOverview(),
  ])
  const categoryRankData = [...(cat.data || [])].sort((a, b) => (b.value || 0) - (a.value || 0))
  await nextTick()

  make(trendRef.value).setOption({
    color: [color, gold],
    tooltip: { trigger: 'axis' },
    legend: {},
    grid: { left: 50, right: 60, top: 50, bottom: 40 },
    xAxis: { type: 'category', data: trend.data.dates },
    yAxis: [{ type: 'value', name: '订单' }, { type: 'value', name: '金额' }],
    series: [
      { name: '订单数', type: 'bar', data: trend.data.counts, itemStyle: { color } },
      { name: '金额', type: 'line', yAxisIndex: 1, smooth: true, data: trend.data.amounts, itemStyle: { color: gold } },
    ],
  })

  make(catRef.value).setOption({
    color: [gold],
    tooltip: { trigger: 'axis' },
    grid: { left: 100, right: 30, top: 30, bottom: 40 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', inverse: true, data: categoryRankData.map(d => d.name) },
    series: [{ type: 'bar', data: categoryRankData.map(d => d.value), itemStyle: { color: gold } }],
  })

  make(statusRef.value).setOption({
    color: [color, '#9A4A58', gold, '#9E7F49', '#B77782'],
    tooltip: { trigger: 'item' },
    legend: { orient: 'vertical', right: 10, top: 'middle' },
    series: [{
      type: 'pie', radius: ['40%', '68%'], center: ['38%', '55%'],
      data: st.data, label: { formatter: '{b}: {c}' },
    }],
  })

  make(rankRef.value).setOption({
    color: [color],
    tooltip: { trigger: 'axis' },
    grid: { left: 160, right: 30, top: 30, bottom: 40 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', data: rank.data.map(d => d.title).reverse() },
    series: [{ type: 'bar', data: rank.data.map(d => d.view_count).reverse(), itemStyle: { color } }],
  })

  make(wordRef.value).setOption({
    tooltip: {},
    series: [{
      type: 'wordCloud',
      shape: 'circle',
      sizeRange: [14, 48],
      rotationRange: [-30, 30],
      textStyle: {
        color: () => [color, gold, '#9A4A58', '#2C2C2E'][Math.floor(Math.random() * 4)],
      },
      data: words.data || [],
    }],
  })

  make(forumTrendRef.value).setOption({
    color: [gold],
    tooltip: { trigger: 'axis' },
    grid: { left: 48, right: 24, top: 36, bottom: 40 },
    xAxis: { type: 'category', data: forum.data.trend.dates },
    yAxis: { type: 'value', name: '发帖' },
    series: [{ type: 'line', smooth: true, areaStyle: {}, data: forum.data.trend.counts, itemStyle: { color: gold } }],
  })

  make(forumTypeRef.value).setOption({
    color: [color, gold, '#9A4A58'],
    tooltip: { trigger: 'item' },
    legend: { bottom: 0 },
    series: [{ type: 'pie', radius: '62%', data: forum.data.types, label: { formatter: '{b}: {c}' } }],
  })

  make(interactionRef.value).setOption({
    color: [color, gold],
    tooltip: { trigger: 'axis' },
    legend: {},
    grid: { left: 120, right: 30, top: 42, bottom: 40 },
    xAxis: { type: 'value' },
    yAxis: { type: 'category', data: rank.data.map(d => d.title).reverse() },
    series: [
      { name: '浏览', type: 'bar', data: rank.data.map(d => d.view_count).reverse(), itemStyle: { color } },
      { name: '收藏', type: 'bar', data: rank.data.map(d => d.favorite_count).reverse(), itemStyle: { color: gold } },
    ],
  })
}
onMounted(() => { load(); window.addEventListener('resize', resize) })
onBeforeUnmount(() => { charts.forEach(c => c.dispose()); window.removeEventListener('resize', resize) })
function resize() { charts.forEach(c => c.resize()) }
</script>

<style scoped>
.statistics { display: flex; flex-direction: column; gap: 16px; }
.filter-bar { display: flex; align-items: center; }
.row { display: grid; gap: 16px; grid-template-columns: 1fr; }
.row.two { grid-template-columns: 1fr 1fr; }
.card {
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
.chart { width: 100%; height: 340px; }
</style>
