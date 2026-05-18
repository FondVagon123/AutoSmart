<template>
  <main class="page">
    <section class="hero">
      <h1>Порівняння моделей</h1>
      <p>Оберіть два автомобілі, щоб порівняти їх за Smart Score та основними характеристиками.</p>
    </section>

    <section class="panel">
      <h2>Оберіть авто для порівняння</h2>

      <div class="manager-grid">
        <select v-model.number="firstCarId">
          <option disabled value="">Перше авто</option>
          <option v-for="car in cars" :key="car.id" :value="car.id">
            {{ car.brand }} {{ car.model }} — {{ car.year }} — {{ car.price }} $
          </option>
        </select>

        <select v-model.number="secondCarId">
          <option disabled value="">Друге авто</option>
          <option v-for="car in cars" :key="car.id" :value="car.id">
            {{ car.brand }} {{ car.model }} — {{ car.year }} — {{ car.price }} $
          </option>
        </select>
      </div>
    </section>

    <section v-if="firstCar && secondCar" class="panel">
      <h2>Результат порівняння</h2>

      <div class="compare-grid">
        <div class="compare-card">
          <img
            v-if="firstCar.image_url"
            :src="firstCar.image_url"
            :alt="firstCar.brand"
          />

          <h3>{{ firstCar.brand }} {{ firstCar.model }}</h3>

          <div class="score">
            Smart Score: {{ firstCar.smart_score }}
          </div>
        </div>

        <div class="compare-card">
          <img
            v-if="secondCar.image_url"
            :src="secondCar.image_url"
            :alt="secondCar.brand"
          />

          <h3>{{ secondCar.brand }} {{ secondCar.model }}</h3>

          <div class="score">
            Smart Score: {{ secondCar.smart_score }}
          </div>
        </div>
      </div>

      <table class="compare-table">
        <tbody>
          <tr>
            <th>Показник</th>
            <th>{{ firstCar.brand }} {{ firstCar.model }}</th>
            <th>{{ secondCar.brand }} {{ secondCar.model }}</th>
          </tr>

          <tr>
            <td>Smart Score</td>
            <td :class="{ better: firstCar.smart_score > secondCar.smart_score }">
              {{ firstCar.smart_score }}
            </td>
            <td :class="{ better: secondCar.smart_score > firstCar.smart_score }">
              {{ secondCar.smart_score }}
            </td>
          </tr>

          <tr>
            <td>Ціна</td>
            <td :class="{ better: firstCar.price < secondCar.price }">
              {{ firstCar.price }} $
            </td>
            <td :class="{ better: secondCar.price < firstCar.price }">
              {{ secondCar.price }} $
            </td>
          </tr>

          <tr>
            <td>Рік випуску</td>
            <td :class="{ better: firstCar.year > secondCar.year }">
              {{ firstCar.year }}
            </td>
            <td :class="{ better: secondCar.year > firstCar.year }">
              {{ secondCar.year }}
            </td>
          </tr>

          <tr>
            <td>Пробіг</td>
            <td :class="{ better: firstCar.mileage < secondCar.mileage }">
              {{ firstCar.mileage }} км
            </td>
            <td :class="{ better: secondCar.mileage < firstCar.mileage }">
              {{ secondCar.mileage }} км
            </td>
          </tr>

          <tr>
            <td>Пальне</td>
            <td>{{ firstCar.fuel }}</td>
            <td>{{ secondCar.fuel }}</td>
          </tr>

          <tr>
            <td>Коробка</td>
            <td>{{ firstCar.gearbox }}</td>
            <td>{{ secondCar.gearbox }}</td>
          </tr>

          <tr>
            <td>Кузов</td>
            <td>{{ firstCar.body_type }}</td>
            <td>{{ secondCar.body_type }}</td>
          </tr>

          <tr>
            <td>Місто</td>
            <td>{{ firstCar.city }}</td>
            <td>{{ secondCar.city }}</td>
          </tr>
        </tbody>
      </table>

      <div class="result">
        <b>Рекомендація системи:</b>
        {{ recommendation }}
      </div>
    </section>
  </main>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'

const cars = ref([])
const firstCarId = ref('')
const secondCarId = ref('')

const firstCar = computed(() =>
  cars.value.find(car => car.id === firstCarId.value)
)

const secondCar = computed(() =>
  cars.value.find(car => car.id === secondCarId.value)
)

const recommendation = computed(() => {
  if (!firstCar.value || !secondCar.value) return ''

  if (firstCar.value.smart_score > secondCar.value.smart_score) {
    return `Кращим варіантом за Smart Score є ${firstCar.value.brand} ${firstCar.value.model}.`
  }

  if (secondCar.value.smart_score > firstCar.value.smart_score) {
    return `Кращим варіантом за Smart Score є ${secondCar.value.brand} ${secondCar.value.model}.`
  }

  return 'Обидва автомобілі мають однаковий Smart Score, тому варто додатково врахувати ціну, пробіг і рік випуску.'
})

async function loadCars() {
  cars.value = (await api.get('/cars/')).data
}

onMounted(loadCars)
</script>