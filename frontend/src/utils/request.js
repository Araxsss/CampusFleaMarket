import axios from 'axios'
import { ElMessage } from 'element-plus'

const request = axios.create({
  baseURL: '/api',
  timeout: 15000,
})

request.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) config.headers.Authorization = 'Bearer ' + token
  return config
})

request.interceptors.response.use(
  response => {
    const res = response.data
    if (res && typeof res === 'object' && 'code' in res) {
      if (res.code === 200) return res
      ElMessage.error(res.msg || '请求失败')
      if (res.code === 401) {
        localStorage.clear()
        setTimeout(() => (location.href = '/login'), 600)
      }
      return Promise.reject(res)
    }
    return response.data
  },
  err => {
    ElMessage.error(err?.response?.data?.msg || err.message || '网络异常')
    return Promise.reject(err)
  }
)

export default request
