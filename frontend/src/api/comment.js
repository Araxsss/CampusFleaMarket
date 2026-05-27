import request from '@/utils/request'

export const commentApi = {
  list: (params) => request.get('/comment/list', { params }),
  create: (data) => request.post('/comment/create', data),
  reply: (id, reply) => request.put(`/comment/reply/${id}`, { reply }),
  toggle: (id) => request.put(`/comment/toggle/${id}`),
  delete: (id) => request.delete(`/comment/delete/${id}`),
}
