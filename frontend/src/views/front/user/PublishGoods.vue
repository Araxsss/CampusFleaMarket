<template>
  <div class="card-s14">
    <div class="title-bar">发布闲置商品</div>
    <el-form :model="form" label-width="100px" style="max-width:720px">
      <el-form-item label="商品标题"><el-input v-model="form.title" maxlength="100" show-word-limit /></el-form-item>
      <el-form-item label="所属分类">
        <el-select v-model="form.category_id" style="width:100%">
          <el-option v-for="c in categories" :key="c.id" :label="c.name" :value="c.id" />
        </el-select>
      </el-form-item>
      <el-form-item label="售价">
        <el-input-number v-model="form.price" :min="0" :precision="2" />
        <span style="margin:0 16px;color:#999">原价</span>
        <el-input-number v-model="form.original_price" :min="0" :precision="2" />
      </el-form-item>
      <el-form-item label="新旧程度">
        <el-radio-group v-model="form.condition">
          <el-radio value="全新">全新</el-radio>
          <el-radio value="九成新">九成新</el-radio>
          <el-radio value="八成新">八成新</el-radio>
          <el-radio value="其他">其他</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-form-item label="库存"><el-input-number v-model="form.stock" :min="1" /></el-form-item>
      <el-form-item label="封面图">
        <el-upload
          :action="uploadUrl"
          :headers="uploadHeaders()"
          :show-file-list="false"
          name="file"
          :on-success="onCoverSuccess"
        >
          <img v-if="form.cover" :src="getImageUrl(form.cover)" class="cover-preview" />
          <div v-else class="cover-upload">
            <el-icon><Plus /></el-icon><div>上传封面</div>
          </div>
        </el-upload>
      </el-form-item>
      <el-form-item label="商品图集">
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
        <MediaEditor v-model="form.description" placeholder="请输入商品描述..." />
      </el-form-item>
      <el-form-item>
        <el-button type="primary" @click="submit">提交审核</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { goodsApi } from '@/api/goods'
import { categoryApi } from '@/api/category'
import { useUserStore } from '@/store/user'
import MediaEditor from '@/components/MediaEditor.vue'
import { uploadUrl, uploadHeaders, getImageUrl } from '@/utils/image'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const categories = ref([])
const imageFileList = ref([])

const form = reactive({
  title: '', category_id: '', price: 0, original_price: 0, stock: 1,
  cover: '', images: [], condition: '九成新', description: '',
})

async function load() {
  const res = await categoryApi.list()
  categories.value = res.data || []
}
function onCoverSuccess(res) {
  if (res.code === 200) form.cover = res.data
}
function onImageSuccess(res) {
  if (res.code === 200) {
    form.images.push(res.data)
    imageFileList.value.push({ name: res.data, url: getImageUrl(res.data), path: res.data })
  }
}
function onImageRemove(file) {
  const p = file.path || file.response?.data
  form.images = form.images.filter(x => x !== p)
}
async function submit() {
  if (!form.title) return ElMessage.warning('请填写标题')
  if (!form.category_id) return ElMessage.warning('请选择分类')
  if (!form.cover) return ElMessage.warning('请上传封面图')
  await goodsApi.create({ ...form, seller_id: userStore.userInfo.id })
  ElMessage.success('发布成功，等待管理员审核')
  router.push('/user/my-goods')
}
onMounted(load)
</script>

<style scoped>
.title-bar { font-size: 18px; font-weight: 700; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 2px solid var(--accent-color); letter-spacing: 2px; }
.cover-preview { width: 140px; height: 140px; object-fit: cover; border-radius: 8px; border: 2px solid var(--accent-color); }
.cover-upload {
  width: 140px; height: 140px;
  border: 2px dashed var(--accent-color);
  border-radius: 8px;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  color: var(--accent-color);
  gap: 6px;
}
</style>
