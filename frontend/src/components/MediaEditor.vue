<template>
  <div class="media-editor">
    <div class="editor-wrap">
      <Toolbar
        style="border-bottom:1px solid #E4E7ED"
        :editor="editorRef"
        :default-config="toolbarConfig"
        :mode="mode"
      />
      <Editor
        v-model="html"
        :default-config="editorConfig"
        :mode="mode"
        style="height: 280px; overflow-y: hidden"
        @on-created="onCreated"
        @on-change="onChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, shallowRef, watch, onBeforeUnmount } from 'vue'
import '@wangeditor/editor/dist/css/style.css'
import { Editor, Toolbar } from '@wangeditor/editor-for-vue'

const props = defineProps({
  modelValue: { type: String, default: '' },
  placeholder: { type: String, default: '请输入内容...' },
})
const emit = defineEmits(['update:modelValue'])

const editorRef = shallowRef()
const html = ref(props.modelValue || '')
const mode = 'default'
const toolbarConfig = {}
const editorConfig = {
  placeholder: props.placeholder,
  MENU_CONF: {
    uploadImage: {
      server: '/api/file/upload',
      fieldName: 'file',
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token') || ''}`,
      },
      customInsert(res, insertFn) {
        if (res?.code === 200 && res?.data) {
          insertFn(res.data)
        }
      },
    },
  },
}

function onCreated(editor) {
  editorRef.value = editor
}
function onChange() {
  emit('update:modelValue', html.value || '')
}
watch(
  () => props.modelValue,
  (val) => {
    if ((val || '') !== (html.value || '')) html.value = val || ''
  }
)

onBeforeUnmount(() => {
  const editor = editorRef.value
  if (editor) editor.destroy()
})
</script>

<style scoped>
.editor-wrap {
  border: 1px solid #dcdfe6;
  border-radius: 6px;
}
</style>
