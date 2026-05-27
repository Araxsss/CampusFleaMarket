import request from '@/utils/request'

export const loginLogApi = {
  list: (params) => request.get('/loginlog/list', { params }),
  delete: (id) => request.delete(`/loginlog/delete/${id}`),
  clear: () => request.delete('/loginlog/clear'),
}
