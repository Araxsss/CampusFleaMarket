import request from '@/utils/request'

export const bannerApi = {
  list: (params) => request.get('/banner/list', { params }),
  create: (data) => request.post('/banner/create', data),
  update: (id, data) => request.put(`/banner/update/${id}`, data),
  delete: (id) => request.delete(`/banner/delete/${id}`),
}
