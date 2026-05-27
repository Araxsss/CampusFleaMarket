import request from '@/utils/request'

export const chatApi = {
  conversations: (params) => request.get('/chat/conversations', { params }),
  createConversation: (data) => request.post('/chat/conversations', data),
  messages: (id) => request.get(`/chat/conversations/${id}/messages`),
  sendMessage: (id, data) => request.post(`/chat/conversations/${id}/messages`, data),
  read: (id) => request.post(`/chat/conversations/${id}/read`),
}

