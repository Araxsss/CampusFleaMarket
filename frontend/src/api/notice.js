import request from '@/utils/request'

export const noticeApi = {
  list: (params) => request.get('/notice/list', { params }),
  detail: (id) => request.get(`/notice/detail/${id}`),
  create: (data) => request.post('/notice/create', data),
  update: (id, data) => request.put(`/notice/update/${id}`, data),
  delete: (id) => request.delete(`/notice/delete/${id}`),
}
