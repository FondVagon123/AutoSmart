<template>
  <main class="page">
    <h1>Кабінет менеджера</h1>

    <div v-if="auth.user?.role !== 'manager'" class="warning">
      Доступ лише для менеджера.
    </div>

    <template v-else>
      <section class="stats" v-if="report">
        <div><b>{{ report.total_cars }}</b><span>Авто</span></div>
        <div><b>{{ report.total_applications }}</b><span>Заявки</span></div>
        <div><b>{{ report.sold_cars }}</b><span>Продано</span></div>
        <div><b>{{ report.average_price }} $</b><span>Середня ціна</span></div>
        <div><b>{{ report.popular_brand }}</b><span>Популярна марка</span></div>
      </section>

      <section class="manager-grid">
        <form @submit.prevent="saveCar" class="panel">
          <h2>{{ editingId ? 'Редагувати авто' : 'Додати авто' }}</h2>

          <input v-model="form.brand" placeholder="Марка" required />
          <input v-model="form.model" placeholder="Модель" required />
          <input v-model.number="form.year" type="number" placeholder="Рік" required />
          <input v-model.number="form.price" type="number" placeholder="Ціна $" required />
          <input v-model.number="form.mileage" type="number" placeholder="Пробіг" required />
          <input v-model="form.fuel" placeholder="Пальне" required />
          <input v-model="form.gearbox" placeholder="Коробка" required />
          <input v-model="form.body_type" placeholder="Кузов" required />
          <input v-model="form.city" placeholder="Місто" required />
          <input v-model="form.vin" placeholder="VIN" />

          <select v-model="form.status">
            <option value="active">active</option>
            <option value="reserved">reserved</option>
            <option value="sold">sold</option>
            <option value="checking">checking</option>
          </select>

          <input v-model="form.image_url" placeholder="URL фото" />
          <textarea v-model="form.description" placeholder="Опис"></textarea>

          <button>{{ editingId ? 'Зберегти' : 'Додати' }}</button>

          <button type="button" class="secondary" @click="clearForm">
            Очистити
          </button>
        </form>

        <div class="panel">
          <h2>Заявки покупців</h2>

          <div v-if="applications.length === 0" class="warning">
            Заявок поки немає.
          </div>

          <div
            v-for="a in applications"
            :key="a.id"
            class="row"
            style="align-items:flex-start"
          >
            <div style="width:100%">
              <div v-if="getCarById(a.car_id)">
                <b>
                  Заявка #{{ a.id }} •
                  {{ getCarById(a.car_id).brand }}
                  {{ getCarById(a.car_id).model }}
                </b>

                <p class="hint">
                  Рік: {{ getCarById(a.car_id).year }} •
                  Ціна: {{ getCarById(a.car_id).price }} $ •
                  Пробіг: {{ getCarById(a.car_id).mileage }} км
                </p>

                <p class="hint" v-if="a.user">
                  Покупець:
                  <b>{{ a.user.full_name }}</b> • {{ a.user.email }}
                </p>

                <p class="hint" v-else>
                  Покупець: користувач #{{ a.user_id }}
                </p>
              </div>

              <div v-else>
                <b>Заявка #{{ a.id }} • авто #{{ a.car_id }}</b>
              </div>

              <p class="hint">
                Текст заявки: {{ a.comment || 'Коментар не вказано' }}
              </p>

              <p class="hint">
                Поточний статус: <b>{{ a.status }}</b>
              </p>

              <select
                @change="updateApp(a.id, $event.target.value)"
                :value="a.status"
              >
                <option value="new">new</option>
                <option value="processing">processing</option>
                <option value="closed">closed</option>
              </select>

              <textarea
                v-model="applicationReplies[a.id]"
                placeholder="Відповідь менеджера на заявку"
              ></textarea>

              <div style="display:flex;gap:10px;flex-wrap:wrap">
                <button @click="replyToApplication(a)">
                  Відповісти
                </button>

                <button class="secondary" @click="openChat(a)">
                  Відкрити чат
                </button>

                <button class="danger" @click="deleteApplication(a.id)">
                  Видалити заявку
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="panel" id="chat-section">
        <h2>
          Чат з покупцем
          <span v-if="selectedChatApplication?.user">
            {{ selectedChatApplication.user.full_name }}
          </span>
        </h2>

        <div v-if="!selectedChat" class="warning">
          Оберіть заявку та натисніть «Відкрити чат».
        </div>

        <div v-else class="chat-message-block">
          <div class="chat-info">
            <div>
              <h3>
                {{ getCarById(selectedChat.car_id)?.brand }}
                {{ getCarById(selectedChat.car_id)?.model }}
              </h3>

              <p class="hint">
                Рік: {{ getCarById(selectedChat.car_id)?.year }} •
                Ціна: {{ getCarById(selectedChat.car_id)?.price }} $ •
                Пробіг: {{ getCarById(selectedChat.car_id)?.mileage }} км
              </p>

              <p class="hint" v-if="selectedChatApplication?.user">
                Покупець:
                <b>{{ selectedChatApplication.user.full_name }}</b> •
                {{ selectedChatApplication.user.email }}
              </p>

              <p class="hint" v-else>
                Покупець: користувач #{{ selectedChat.user_id }}
              </p>
            </div>
          </div>

          <div class="chat-thread">
            <div
              v-for="m in currentChatMessages"
              :key="m.id"
              :class="[
                'chat-bubble',
                m.text.startsWith('Менеджер') ||
                m.text.startsWith('Відповідь менеджера')
                  ? 'manager-bubble'
                  : 'buyer-bubble'
              ]"
            >
              {{ m.text }}
            </div>
          </div>

          <textarea
            v-model="chatReplies[selectedChat.car_id]"
            placeholder="Напишіть повідомлення..."
          ></textarea>

          <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:12px">
            <button @click="replyToChat(selectedChat.car_id)">
              Надіслати повідомлення
            </button>

            <button
              v-if="currentChatMessages.length > 0"
              class="danger"
              @click="deleteMessage(currentChatMessages[currentChatMessages.length - 1].id)"
            >
              Видалити останнє повідомлення
            </button>
          </div>
        </div>
      </section>

      <section class="panel">
        <h2>Оголошення</h2>

        <div v-for="car in cars" :key="car.id" class="row">
          <span>
            {{ car.brand }} {{ car.model }} —
            {{ car.price }} $ —
            {{ car.status }} —
            Smart Score {{ car.smart_score }}
          </span>

          <div>
            <button @click="editCar(car)">
              Редагувати
            </button>

            <button class="danger" @click="deleteCar(car.id)">
              Видалити
            </button>
          </div>
        </div>
      </section>
    </template>
  </main>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()

const cars = ref([])
const applications = ref([])
const messages = ref([])
const report = ref(null)
const editingId = ref(null)

const applicationReplies = ref({})
const chatReplies = ref({})
const selectedChat = ref(null)

const form = ref({
  brand: '',
  model: '',
  year: 2020,
  price: 10000,
  mileage: 100000,
  fuel: 'Бензин',
  gearbox: 'Автомат',
  body_type: 'Седан',
  city: 'Київ',
  vin: '',
  status: 'active',
  description: '',
  image_url: ''
})

const selectedChatApplication = computed(() => {
  if (!selectedChat.value) return null

  return applications.value.find(app =>
    app.car_id === selectedChat.value.car_id &&
    app.user_id === selectedChat.value.user_id
  )
})

const currentChatMessages = computed(() => {
  if (!selectedChat.value) return []

  return messages.value.filter(msg =>
    msg.car_id === selectedChat.value.car_id
  )
})

function getCarById(carId) {
  return cars.value.find(car => car.id === carId)
}

async function loadAll() {
  if (auth.user?.role !== 'manager') return

  cars.value = (await api.get('/cars/')).data
  applications.value = (await api.get('/applications/')).data
  report.value = (await api.get('/reports/summary')).data

  try {
    messages.value = (await api.get('/messages/')).data
  } catch (e) {
    console.log(e)
  }
}

async function saveCar() {
  if (editingId.value) {
    await api.put(`/cars/${editingId.value}`, form.value)
  } else {
    await api.post('/cars/', form.value)
  }

  clearForm()
  loadAll()
}

function editCar(car) {
  editingId.value = car.id
  form.value = { ...car }
}

function clearForm() {
  editingId.value = null

  form.value = {
    brand: '',
    model: '',
    year: 2020,
    price: 10000,
    mileage: 100000,
    fuel: 'Бензин',
    gearbox: 'Автомат',
    body_type: 'Седан',
    city: 'Київ',
    vin: '',
    status: 'active',
    description: '',
    image_url: ''
  }
}

async function deleteCar(id) {
  if (confirm('Видалити оголошення?')) {
    await api.delete(`/cars/${id}`)
    loadAll()
  }
}

async function updateApp(id, status) {
  await api.patch(`/applications/${id}/status`, null, {
    params: { status }
  })

  loadAll()
}

async function deleteApplication(id) {
  if (confirm('Видалити заявку?')) {
    await api.delete(`/applications/${id}`)
    loadAll()
  }
}

async function replyToApplication(application) {
  const text = applicationReplies.value[application.id]

  if (!text) {
    alert('Напишіть відповідь')
    return
  }

  await api.post('/messages/', {
    car_id: application.car_id,
    text: `Відповідь менеджера: ${text}`
  })

  applicationReplies.value[application.id] = ''
  openChat(application)
  await loadAll()
}

async function replyToChat(carId) {
  const text = chatReplies.value[carId]

  if (!text) {
    alert('Напишіть повідомлення')
    return
  }

  await api.post('/messages/', {
    car_id: carId,
    text: `Менеджер: ${text}`
  })

  chatReplies.value[carId] = ''
  await loadAll()
}

async function deleteMessage(id) {
  if (confirm('Видалити повідомлення?')) {
    await api.delete(`/messages/${id}`)
    await loadAll()
  }
}

function openChat(application) {
  selectedChat.value = {
    user_id: application.user_id,
    car_id: application.car_id
  }

  const chatSection = document.getElementById('chat-section')

  if (chatSection) {
    chatSection.scrollIntoView({
      behavior: 'smooth'
    })
  }
}

onMounted(loadAll)
</script>