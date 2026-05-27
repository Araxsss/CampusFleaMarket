import request from '@/utils/request'

export const feedbackApi = {
  list: (params) => request.get('/feedback/list', { params }),
  create: (data) => request.post('/feedback/create', data),
  reply: (id, reply) => request.put(`/feedback/reply/${id}`, { reply }),
  delete: (id) => request.delete(`/feedback/delete/${id}`),
}
