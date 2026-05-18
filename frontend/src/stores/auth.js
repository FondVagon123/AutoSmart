import { defineStore } from 'pinia'
import api from '../api'
export const useAuthStore = defineStore('auth', {
  state: () => ({ user: JSON.parse(localStorage.getItem('user') || 'null'), token: localStorage.getItem('token') }),
  actions: {
    async login(email, password) {
      const res = await api.post('/auth/login', { email, password })
      this.user = res.data.user; this.token = res.data.access_token
      localStorage.setItem('token', this.token); localStorage.setItem('user', JSON.stringify(this.user))
    },
    async register(full_name, email, password) {
      const res = await api.post('/auth/register', { full_name, email, password })
      this.user = res.data.user; this.token = res.data.access_token
      localStorage.setItem('token', this.token); localStorage.setItem('user', JSON.stringify(this.user))
    },
    logout() { this.user = null; this.token = null; localStorage.removeItem('token'); localStorage.removeItem('user') }
  }
})
