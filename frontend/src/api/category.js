import request from '@/utils/request'

export const categoryApi = {
  list: (params) => request.get('/category/list', { params }),
  create: (data) => request.post('/category/create', data),
  update: (id, data) => request.put(`/category/update/${id}`, data),
  delete: (id) => request.delete(`/category/delete/${id}`),
}
