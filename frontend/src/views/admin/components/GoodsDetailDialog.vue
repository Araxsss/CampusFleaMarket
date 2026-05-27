<template>
  <el-dialog v-model="visible" title="商品详情" width="720px" @close="onClose">
    <div v-if="data" class="g-detail">
      <div class="g-cover">
        <el-image :src="getImageUrl(data.cover)" fit="cover" style="width:100%;height:240px;border-radius:6px" />
        <div v-if="data.image_list && data.image_list.length" class="g-thumbs">
          <el-image
            v-for="(img, i) in data.image_list"
            :key="i"
            :src="getImageUrl(img)"
            :preview-src-list="data.image_list.map(getImageUrl)"
            :initial-index="i"
            fit="cover"
            style="width:64px;height:64px;border-radius:4px;margin-right:6px;cursor:pointer"
          />
        </div>
      </div>
      <el-descriptions :column="2" border style="margin-top:14px">
        <el-descriptions-item label="ID">{{ data.id }}</el-descriptions-item>
        <el-descriptions-item label="状态"><el-tag>{{ data.status }}</el-tag></el-descriptions-item>
        <el-descriptions-item label="标题" :span="2">{{ data.title }}</el-descriptions-item>
        <el-descriptions-item label="分类">{{ data.category_name }}</el-descriptions-item>
        <el-descriptions-item label="卖家">{{ data.seller_name }}</el-descriptions-item>
        <el-descriptions-item label="售价"><span class="price-red">￥{{ data.price }}</span></el-descriptions-item>
        <el-descriptions-item label="原价">{{ data.original_price ? '￥' + data.original_price : '—' }}</el-descriptions-item>
        <el-descriptions-item label="库存">{{ data.stock }}</el-descriptions-item>
        <el-descriptions-item label="成色">{{ data.condition }}</el-descriptions-item>
        <el-descriptions-item label="浏览次数">{{ data.view_count }}</el-descriptions-item>
        <el-descriptions-item label="收藏次数">{{ data.favorite_count }}</el-descriptions-item>
        <el-descriptions-item label="发布时间" :span="2">{{ data.create_time }}</el-descriptions-item>
        <el-descriptions-item label="商品描述" :span="2">
          <div style="white-space:pre-wrap;line-height:1.6">{{ data.description }}</div>
        </el-descriptions-item>
      </el-descriptions>
    </div>
    <template #footer>
      <el-button type="primary" @click="visible = false">关闭</el-button>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, watch } from 'vue'
import { goodsApi } from '@/api/goods'
import { getImageUrl } from '@/utils/image'

const props = defineProps({ id: { type: Number, default: 0 } })
const emit = defineEmits(['close'])
const visible = ref(false)
const data = ref(null)

watch(() => props.id, async (id) => {
  if (id) {
    visible.value = true
    const res = await goodsApi.detail(id)
    data.value = res.data
  }
})

function onClose() {
  data.value = null
  emit('close')
}
</script>

<style scoped>
.g-thumbs { margin-top: 8px; display: flex; flex-wrap: wrap; }
</style>
