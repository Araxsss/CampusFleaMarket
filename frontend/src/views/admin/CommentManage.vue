<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-select v-model="filter.status" clearable placeholder="状态" style="width:140px">
        <el-option label="正常" :value="1" />
        <el-option label="已屏蔽" :value="0" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="goods_title" label="商品" />
      <el-table-column prop="user_name" label="用户" width="120" />
      <el-table-column label="评分" width="160">
        <template #default="{row}"><el-rate :model-value="row.rating" disabled /></template>
      </el-table-column>
      <el-table-column prop="content" label="内容" show-overflow-tooltip />
      <el-table-column label="状态" width="100">
        <template #default="{row}"><el-tag :type="row.status === 1 ? 'success' : 'info'">{{ row.status === 1 ? '正常' : '已屏蔽' }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="时间" width="170" />
      <el-table-column label="操作" width="240" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="openDetail(row)">详情</el-button>
          <el-button size="small" @click="toggle(row)">{{ row.status === 1 ? '屏蔽' : '恢复' }}</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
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

    <el-dialog v-model="detailVisible" title="评价详情" width="540px">
      <div v-if="detail">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="ID">{{ detail.id }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="detail.status === 1 ? 'success' : 'info'">{{ detail.status === 1 ? '正常' : '已屏蔽' }}</el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="商品" :span="2">{{ detail.goods_title }}</el-descriptions-item>
          <el-descriptions-item label="用户">{{ detail.user_name }}</el-descriptions-item>
          <el-descriptions-item label="评分">
            <el-rate :model-value="detail.rating" disabled />
          </el-descriptions-item>
          <el-descriptions-item label="评价内容" :span="2">
            <div style="white-space:pre-wrap;line-height:1.6">{{ detail.content }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="卖家回复" :span="2">
            <div style="white-space:pre-wrap;line-height:1.6;color:#9A4A58">{{ detail.reply || '—' }}</div>
          </el-descriptions-item>
          <el-descriptions-item label="评价时间" :span="2">{{ detail.create_time }}</el-descriptions-item>
        </el-descriptions>
      </div>
      <template #footer><el-button type="primary" @click="detailVisible = false">关闭</el-button></template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { commentApi } from '@/api/comment'
import { ElMessage } from 'element-plus'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const filter = reactive({ status: '', page: 1, size: 10 })
const detailVisible = ref(false)
const detail = ref(null)

async function load() {
  loading.value = true
  try {
    const params = { ...filter }
    const res = await commentApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally { loading.value = false }
}
function search() { filter.page = 1; load() }
function reset() { filter.status = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
function openDetail(row) { detail.value = row; detailVisible.value = true }
async function toggle(row) { await commentApi.toggle(row.id); ElMessage.success('操作成功'); load() }
async function del(id) { await commentApi.delete(id); ElMessage.success('删除成功'); load() }
onMounted(load)
</script>
