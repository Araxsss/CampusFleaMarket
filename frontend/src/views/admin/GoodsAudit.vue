<template>
  <div class="admin-table-card">
    <div class="admin-filter-bar">
      <h3 style="margin:0;color:var(--primary-color);letter-spacing:2px">待审核商品</h3>
    </div>
    <el-table :data="list" v-loading="loading" stripe>
      <el-table-column label="封面" width="90">
        <template #default="{row}"><el-image :src="getImageUrl(row.cover)" style="width:60px;height:60px" fit="cover" /></template>
      </el-table-column>
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="category_name" label="分类" width="110" />
      <el-table-column prop="seller_name" label="卖家" width="110" />
      <el-table-column label="价格" width="110">
        <template #default="{row}"><span class="price-red">￥{{ row.price }}</span></template>
      </el-table-column>
      <el-table-column prop="condition" label="成色" width="90" />
      <el-table-column prop="description" label="描述" show-overflow-tooltip />
      <el-table-column prop="create_time" label="提交时间" width="170" />
      <el-table-column label="操作" width="240" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="showDetail(row.id)">详情</el-button>
          <el-button size="small" type="success" @click="audit(row, true)">通过</el-button>
          <el-button size="small" type="danger" @click="audit(row, false)">拒绝</el-button>
        </template>
      </el-table-column>
    </el-table>
    <GoodsDetailDialog :id="detailId" @close="detailId = 0" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { goodsApi } from '@/api/goods'
import { getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'
import GoodsDetailDialog from './components/GoodsDetailDialog.vue'

const list = ref([])
const loading = ref(false)
const detailId = ref(0)
function showDetail(id) { detailId.value = 0; setTimeout(() => detailId.value = id, 0) }
async function load() {
  loading.value = true
  try {
    const res = await goodsApi.list({ status: '待审核', size: 100 })
    list.value = res.data.records || []
  } finally { loading.value = false }
}
async function audit(row, pass) {
  await goodsApi.audit(row.id, pass)
  ElMessage.success(pass ? '已通过' : '已拒绝')
  load()
}
onMounted(load)
</script>
