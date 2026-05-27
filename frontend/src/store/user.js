import { defineStore } from 'pinia'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    role: localStorage.getItem('role') || '',
    userInfo: JSON.parse(localStorage.getItem('userInfo') || 'null'),
  }),
  actions: {
    setLogin(data) {
      this.token = data.token
      this.role = data.role
      this.userInfo = data.user
      localStorage.setItem('token', data.token)
      localStorage.setItem('role', data.role)
      localStorage.setItem('userInfo', JSON.stringify(data.user))
    },
    updateInfo(info) {
      this.userInfo = info
      localStorage.setItem('userInfo', JSON.stringify(info))
    },
    logout() {
      this.token = ''
      this.role = ''
      this.userInfo = null
      localStorage.clear()
    },
  },
})
