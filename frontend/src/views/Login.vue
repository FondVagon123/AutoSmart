<template>
<main class="page narrow">
  <h1>{{ mode==='login'?'Вхід':'Реєстрація' }}</h1>
  <input v-if="mode==='register'" v-model="fullName" placeholder="ПІБ"/>
  <input v-model="email" placeholder="Email"/>
  <input v-model="password" type="password" placeholder="Пароль"/>
  <button @click="submit">{{ mode==='login'?'Увійти':'Зареєструватися' }}</button>
  <p class="hint">Менеджер: manager@example.com / manager123</p>
  <p class="hint">Покупець: buyer@example.com / buyer123</p>
  <button class="secondary" @click="mode=mode==='login'?'register':'login'">{{ mode==='login'?'Створити акаунт':'Уже маю акаунт' }}</button>
</main>
</template>
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
const auth=useAuthStore(), router=useRouter()
const mode=ref('login'), fullName=ref(''), email=ref(''), password=ref('')
async function submit(){
  try{
    if(mode.value==='login') await auth.login(email.value,password.value)
    else await auth.register(fullName.value,email.value,password.value)
    router.push('/')
  }catch(e){ alert(e.response?.data?.detail || 'Помилка авторизації') }
}
</script>
