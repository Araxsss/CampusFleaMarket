<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="filter.keyword" placeholder="用户名" clearable style="width:200px" />
      <el-select v-model="filter.result" clearable placeholder="结果" style="width:120px">
        <el-option label="成功" value="成功" />
        <el-option label="失败" value="失败" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
      <el-popconfirm title="确认清空所有日志？" @confirm="clear">
        <template #reference><el-button type="danger">清空日志</el-button></template>
      </el-popconfirm>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="username" label="用户名" width="130" />
      <el-table-column prop="ip" label="IP" width="150" />
      <el-table-column prop="ua" label="浏览器" show-overflow-tooltip />
      <el-table-column prop="result" label="结果" width="100">
        <template #default="{row}"><el-tag :type="row.result === '成功' ? 'success' : 'danger'">{{ row.result }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="login_time" label="时间" width="180" />
      <el-table-column label="操作" width="110" fixed="right">
        <template #default="{row}">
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
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { loginLogApi } from '@/api/loginlog'
import { ElMessage } from 'element-plus'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const filter = reactive({ keyword: '', result: '', page: 1, size: 10 })

async function load() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    const res = await loginLogApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally { loading.value = false }
}
function search() { filter.page = 1; load() }
function reset() { filter.keyword = ''; filter.result = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
async function del(id) { await loginLogApi.delete(id); ElMessage.success('删除成功'); load() }
async function clear() { await loginLogApi.clear(); ElMessage.success('已清空'); load() }
onMounted(load)
</script>
