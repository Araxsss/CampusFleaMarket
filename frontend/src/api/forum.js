import request from '@/utils/request'

export const forumApi = {
  posts: (params) => request.get('/forum/posts', { params }),
  myPosts: (params) => request.get('/forum/posts', { params: { ...params, mine: 1 } }),
  createPost: (data) => request.post('/forum/posts', data),
  detail: (id) => request.get(`/forum/posts/${id}`),
  updatePost: (id, data) => request.put(`/forum/posts/${id}`, data),
  deletePost: (id) => request.delete(`/forum/posts/${id}`),
  reply: (id, data) => request.post(`/forum/posts/${id}/replies`, data),
  updatePostStatus: (id, status) => request.put(`/forum/admin/posts/${id}/status`, { status }),
  updatePostTop: (id, top) => request.put(`/forum/admin/posts/${id}/top`, { top }),
  updateReplyStatus: (id, status) => request.put(`/forum/admin/replies/${id}/status`, { status }),
}
