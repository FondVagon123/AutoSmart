<template>
  <main class="page">
    <section class="hero">
      <h1>
        AutoSmart — інтелектуальна інформаційна система підтримки продажу автомобілів!
      </h1>

      <p>
        Сучасна цифрова платформа для автоматизації процесів купівлі та продажу
        автомобілів, що поєднує інтелектуальний пошук, Smart Score оцінювання,
        онлайн-комунікацію, аналітичний модуль та систему управління заявками в
        єдиному вебсередовищі.
      </p>
    </section>

    <section class="filters">
      <input
        v-model="filters.brand"
        placeholder="Марка"
      />

      <input
        v-model="filters.model"
        placeholder="Модель"
      />

      <input
        v-model.number="filters.min_price"
        placeholder="Ціна від"
        type="number"
      />

      <input
        v-model.number="filters.max_price"
        placeholder="Ціна до"
        type="number"
      />

      <select v-model="filters.fuel">
        <option value="">Пальне</option>
        <option>Бензин</option>
        <option>Дизель</option>
        <option>Електро</option>
        <option>Гібрид</option>
        <option>Газ/бензин</option>
      </select>

      <button @click="loadCars">
        Пошук
      </button>

      <button
        class="secondary"
        @click="reset"
      >
        Скинути
      </button>
    </section>

    <section class="grid">
      <CarCard
        v-for="car in cars"
        :key="car.id"
        :car="car"
      />
    </section>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'
import CarCard from '../components/CarCard.vue'

const cars = ref([])

const filters = ref({
  brand: '',
  model: '',
  min_price: '',
  max_price: '',
  fuel: ''
})

async function loadCars() {
  const params = {}

  Object.entries(filters.value).forEach(([k, v]) => {
    if (v !== '' && v !== null) {
      params[k] = v
    }
  })

  cars.value = (
    await api.get('/cars/', { params })
  ).data
}

function reset() {
  filters.value = {
    brand: '',
    model: '',
    min_price: '',
    max_price: '',
    fuel: ''
  }

  loadCars()
}

onMounted(loadCars)
</script>