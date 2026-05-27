<template>
  <div class="card-s14">
    <div class="title-bar">我发布的商品</div>
    <div class="table-wrap">
      <el-table :data="list" stripe v-loading="loading">
      <el-table-column label="封面" width="90">
        <template #default="{row}"><el-image :src="getImageUrl(row.cover)" style="width:60px;height:60px" fit="cover" /></template>
      </el-table-column>
      <el-table-column prop="title" label="标题" min-width="180" show-overflow-tooltip />
      <el-table-column prop="category_name" label="分类" width="110" show-overflow-tooltip />
      <el-table-column label="价格" width="110">
        <template #default="{row}"><span class="price-red">￥{{ row.price }}</span></template>
      </el-table-column>
      <el-table-column prop="view_count" label="浏览" width="70" />
      <el-table-column prop="favorite_count" label="收藏" width="70" />
      <el-table-column prop="status" label="状态" width="90">
        <template #default="{row}"><el-tag>{{ row.status }}</el-tag></template>
      </el-table-column>
      <el-table-column prop="create_time" label="发布时间" width="170" show-overflow-tooltip />
      <el-table-column label="操作" width="220" fixed="right">
        <template #default="{row}">
          <el-button size="small" @click="router.push(`/goods/${row.id}`)">查看</el-button>
          <el-button size="small" type="primary" @click="openEdit(row)">编辑</el-button>
          <el-popconfirm title="确认删除？" @confirm="del(row.id)">
            <template #reference><el-button size="small" type="danger">删除</el-button></template>
          </el-popconfirm>
        </template>
      </el-table-column>
      </el-table>
    </div>
    <el-pagination
      background layout="prev, pager, next, total"
      :total="total" :page-size="size" :current-page="page" @current-change="onPage"
      style="margin-top:16px; text-align:right; justify-content:flex-end"
    />

    <el-dialog v-model="editDialog" title="编辑闲置商品" width="760px">
      <el-form :model="editForm" label-width="100px">
        <el-form-item label="标题"><el-input v-model="editForm.title" maxlength="100" show-word-limit /></el-form-item>
        <el-form-item label="价格">
          <el-input-number v-model="editForm.price" :min="0" :precision="2" />
          <span style="margin:0 16px;color:#999">原价</span>
          <el-input-number v-model="editForm.original_price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="库存"><el-input-number v-model="editForm.stock" :min="1" /></el-form-item>
        <el-form-item label="封面图">
          <el-upload :action="uploadUrl" :headers="uploadHeaders()" :show-file-list="false" name="file" :on-success="onCoverSuccess">
            <el-image v-if="editForm.cover" :src="getImageUrl(editForm.cover)" style="width:120px;height:120px;border-radius:8px" fit="cover" />
            <el-button v-else>上传封面</el-button>
          </el-upload>
        </el-form-item>
        <el-form-item label="图集">
          <el-upload
            :action="uploadUrl"
            :headers="uploadHeaders()"
            list-type="picture-card"
            name="file"
            :file-list="imageFileList"
            :on-success="onImageSuccess"
            :on-remove="onImageRemove"
          >
            <el-icon><Plus /></el-icon>
          </el-upload>
        </el-form-item>
        <el-form-item label="商品描述">
          <MediaEditor v-model="editForm.description" placeholder="请输入商品描述..." />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialog = false">取消</el-button>
        <el-button type="primary" @click="saveEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { goodsApi } from '@/api/goods'
import { useUserStore } from '@/store/user'
import MediaEditor from '@/components/MediaEditor.vue'
import { Plus } from '@element-plus/icons-vue'
import { uploadUrl, uploadHeaders, getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const list = ref([])
const total = ref(0)
const page = ref(1)
const size = ref(10)
const loading = ref(false)
const editDialog = ref(false)
const imageFileList = ref([])
const editForm = reactive({
  id: 0, title: '', price: 0, original_price: 0, stock: 1,
  cover: '', images: [], description: '',
})

async function load() {
  loading.value = true
  try {
    const res = await goodsApi.list({ seller_id: userStore.userInfo.id, page: page.value, size: size.value })
    list.value = res.data.records || []
    total.value = res.data.total || 0
  } finally {
    loading.value = false
  }
}
async function del(id) {
  await goodsApi.delete(id)
  ElMessage.success('删除成功')
  load()
}
function openEdit(row) {
  editForm.id = row.id
  editForm.title = row.title || ''
  editForm.price = row.price || 0
  editForm.original_price = row.original_price || 0
  editForm.stock = row.stock || 1
  editForm.cover = row.cover || ''
  editForm.images = row.image_list || []
  editForm.description = row.description || ''
  imageFileList.value = (editForm.images || []).map(p => ({ name: p, url: getImageUrl(p), path: p }))
  editDialog.value = true
}
function onCoverSuccess(res) {
  if (res.code === 200) editForm.cover = res.data
}
function onImageSuccess(res) {
  if (res.code === 200) {
    editForm.images.push(res.data)
    imageFileList.value.push({ name: res.data, url: getImageUrl(res.data), path: res.data })
  }
}
function onImageRemove(file) {
  const p = file.path || file.response?.data
  editForm.images = editForm.images.filter(x => x !== p)
}
async function saveEdit() {
  await goodsApi.update(editForm.id, {
    title: editForm.title,
    price: editForm.price,
    original_price: editForm.original_price,
    stock: editForm.stock,
    cover: editForm.cover,
    images: editForm.images,
    description: editForm.description,
  })
  ElMessage.success('编辑成功')
  editDialog.value = false
  load()
}
function onPage(p) { page.value = p; load() }
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.table-wrap {
  width: 100%;
  max-width: 100%;
  overflow-x: auto;
}
</style>
