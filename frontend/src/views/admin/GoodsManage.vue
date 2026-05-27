<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <el-input v-model="filter.keyword" placeholder="搜索商品标题" clearable style="width:200px" />
      <el-select v-model="filter.category_id" clearable placeholder="分类" style="width:160px">
        <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
      </el-select>
      <el-select v-model="filter.status" clearable placeholder="状态" style="width:120px">
        <el-option label="待审核" value="待审核" />
        <el-option label="上架" value="上架" />
        <el-option label="下架" value="下架" />
        <el-option label="已售" value="已售" />
      </el-select>
      <el-button type="primary" @click="search">查询</el-button>
      <el-button @click="reset">重置</el-button>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column label="封面" width="90">
        <template #default="{row}"><el-image :src="getImageUrl(row.cover)" style="width:60px;height:60px" fit="cover" /></template>
      </el-table-column>
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="category_name" label="分类" width="110" />
      <el-table-column prop="seller_name" label="卖家" width="110" />
      <el-table-column label="价格" width="100">
        <template #default="{row}"><span class="price-red">￥{{ row.price }}</span></template>
      </el-table-column>
      <el-table-column prop="condition" label="成色" width="90" />
      <el-table-column prop="status" label="状态" width="90">
        <template #default="{row}"><el-tag>{{ row.status }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="view_count" label="浏览" width="80" />
      <el-table-column prop="create_time" label="发布时间" width="170" />
      <el-table-column label="操作" width="290" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="showDetail(row.id)">详情</el-button>
          <el-dropdown @command="(s) => changeStatus(row, s)">
            <el-button size="small">切换状态</el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="上架">上架</el-dropdown-item>
                <el-dropdown-item command="下架">下架</el-dropdown-item>
                <el-dropdown-item command="已售">已售</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>
    <GoodsDetailDialog :id="detailId" @close="detailId = 0" />
    <el-pagination
      background layout="prev, pager, next, total, sizes"
      :total="total" :page-size="filter.size" :current-page="filter.page"
      :page-sizes="[10,20,50]"
      @current-change="onPage" @size-change="onSize"
      style="margin-top:16px; justify-content:flex-end"
    />
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { goodsApi } from '@/api/goods'
import { categoryApi } from '@/api/category'
import { getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'
import GoodsDetailDialog from './components/GoodsDetailDialog.vue'

const list = ref([])
const total = ref(0)
const loading = ref(false)
const categories = ref([])
const filter = reactive({ keyword: '', category_id: '', status: '', page: 1, size: 10 })
const detailId = ref(0)
function showDetail(id) { detailId.value = 0; setTimeout(() => detailId.value = id, 0) }

async function load() {
  loading.value = true
  try {
    const params = {}
    for (const k in filter) if (filter[k] !== '' && filter[k] !== null) params[k] = filter[k]
    const res = await goodsApi.list(params)
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally {
    loading.value = false
  }
}
function search() { filter.page = 1; load() }
function reset() { filter.keyword = ''; filter.category_id = ''; filter.status = ''; filter.page = 1; load() }
function onPage(p) { filter.page = p; load() }
function onSize(s) { filter.size = s; load() }
async function changeStatus(row, status) {
  await goodsApi.status(row.id, status)
  ElMessage.success('状态已更新')
  load()
}
async function del(id) {
  await goodsApi.delete(id)
  ElMessage.success('删除成功')
  load()
}
onMounted(async () => {
  const c = await categoryApi.list()
  categories.value = c.data || []
  load()
})
</script>
