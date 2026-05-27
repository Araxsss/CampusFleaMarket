import request from '@/utils/request'

export const goodsApi = {
  list: (params) => request.get('/goods/list', { params }),
  hot: () => request.get('/goods/hot'),
  latest: () => request.get('/goods/latest'),
  detail: (id) => request.get(`/goods/detail/${id}`),
  create: (data) => request.post('/goods/create', data),
  update: (id, data) => request.put(`/goods/update/${id}`, data),
  delete: (id) => request.delete(`/goods/delete/${id}`),
  audit: (id, pass) => request.put(`/goods/audit/${id}`, { pass }),
  status: (id, status) => request.put(`/goods/status/${id}`, { status }),
}
