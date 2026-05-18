<<template>
  <main class="page" v-if="car">
    <div class="detail">
      <img :src="car.image_url || fallback" alt="Фото авто" />

      <div>
        <span class="badge">
          Smart Score: {{ car.smart_score }}/100
        </span>

        <h1>
          {{ car.brand }} {{ car.model }}
        </h1>

        <h2>
          {{ car.price.toLocaleString() }} $
        </h2>

        <p>{{ car.description }}</p>

        <ul>
          <li>Рік: {{ car.year }}</li>
          <li>Пробіг: {{ car.mileage }} км</li>
          <li>Пальне: {{ car.fuel }}</li>
          <li>Коробка: {{ car.gearbox }}</li>
          <li>Кузов: {{ car.body_type }}</li>
          <li>Місто: {{ car.city }}</li>
          <li>VIN: {{ car.vin || 'не вказано' }}</li>
          <li>Статус: {{ car.status }}</li>
        </ul>

        <div class="actions">
          <textarea
            v-model="comment"
            placeholder="Коментар до заявки"
          ></textarea>

          <button @click="createApplication">
            Створити заявку
          </button>
        </div>
      </div>
    </div>
  </main>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '../api'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const car = ref(null)
const comment = ref('')

const fallback =
  'https://images.unsplash.com/photo-1492144534655-ae79c964c9d7'

async function loadCar() {
  car.value = (
    await api.get(`/cars/${route.params.id}`)
  ).data
}

async function createApplication() {
  if (!auth.user) {
    return router.push('/login')
  }

  await api.post('/applications/', {
    car_id: car.value.id,
    comment: comment.value
  })

  alert('Заявку створено')
  comment.value = ''
}

onMounted(() => {
  loadCar()
})
</script>