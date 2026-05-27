import request from '@/utils/request'

export const orderApi = {
  list: (params) => request.get('/orders/list', { params }),
  create: (data) => request.post('/orders/create', data),
  detail: (id) => request.get(`/orders/detail/${id}`),
  pay: (id) => request.put(`/orders/pay/${id}`),
  deliver: (id) => request.put(`/orders/deliver/${id}`),
  confirm: (id) => request.put(`/orders/confirm/${id}`),
  cancel: (id) => request.put(`/orders/cancel/${id}`),
  delete: (id) => request.delete(`/orders/delete/${id}`),
}
