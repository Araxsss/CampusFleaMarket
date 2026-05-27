import request from '@/utils/request'

export const favoriteApi = {
  list: (params) => request.get('/favorite/list', { params }),
  add: (data) => request.post('/favorite/add', data),
  remove: (id) => request.delete(`/favorite/remove/${id}`),
}
