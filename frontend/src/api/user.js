import request from '@/utils/request'

export const userApi = {
  register: (data) => request.post('/user/register', data),
  login: (data) => request.post('/user/login', data),
  forgot: (data) => request.post('/user/forgot', data),
  info: () => request.get('/user/info'),
  update: (data) => request.put('/user/update', data),
  changePassword: (data) => request.put('/user/password', data),
  list: (params) => request.get('/user/list', { params }),
  detail: (id) => request.get(`/user/detail/${id}`),
  adminUpdate: (id, data) => request.put(`/user/admin-update/${id}`, data),
  toggle: (id) => request.put(`/user/toggle/${id}`),
  delete: (id) => request.delete(`/user/delete/${id}`),
  adminList: (params) => request.get('/user/admin/list', { params }),
  adminCreate: (data) => request.post('/user/admin/create', data),
  adminUpdateAdmin: (id, data) => request.put(`/user/admin/update/${id}`, data),
  adminDelete: (id) => request.delete(`/user/admin/delete/${id}`),
}
