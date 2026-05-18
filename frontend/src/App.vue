<template>
  <div>
    <header class="topbar">
      <RouterLink to="/" class="logo">AutoSmart</RouterLink>

      <nav>
        <RouterLink to="/">Головна</RouterLink>
        <RouterLink to="/catalog">Каталог</RouterLink>

        <RouterLink v-if="auth.user && auth.user.role === 'buyer'" to="/compare">
          Порівняння авто
        </RouterLink>

        <RouterLink v-if="auth.user && auth.user.role === 'manager'" to="/manager">
          Кабінет менеджера
        </RouterLink>

        <RouterLink v-if="auth.user && auth.user.role === 'buyer'" to="/buyer">
          Кабінет покупця
        </RouterLink>

        <RouterLink v-if="!auth.user" to="/login">Вхід</RouterLink>

        <button v-else @click="auth.logout()">
          Вийти ({{ auth.user.full_name }})
        </button>
      </nav>
    </header>

    <RouterView />
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'

const auth = useAuthStore()
</script>