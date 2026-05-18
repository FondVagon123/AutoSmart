<template>
  <main class="page">
    <section class="hero">
      <h1>Кабінет покупця</h1>
      <p>
        Тут відображаються ваші заявки, їхні статуси та листування з менеджером.
      </p>
    </section>

    <section class="manager-grid">
      <div class="panel">
        <h2>Мої заявки</h2>

        <div v-if="applications.length === 0" class="warning">
          У вас поки немає створених заявок.
        </div>

        <div v-for="app in applications" :key="app.id" class="row">
          <div style="width:100%">
            <div v-if="getCarById(app.car_id)">
              <b>
                Заявка №{{ app.id }} •
                {{ getCarById(app.car_id).brand }}
                {{ getCarById(app.car_id).model }}
              </b>

              <p class="hint">
                Рік: {{ getCarById(app.car_id).year }} •
                Ціна: {{ getCarById(app.car_id).price }} $ •
                Пробіг: {{ getCarById(app.car_id).mileage }} км
              </p>
            </div>

            <div v-else>
              <b>Заявка №{{ app.id }} • авто №{{ app.car_id }}</b>
            </div>

            <p>{{ app.comment || 'Без коментаря' }}</p>

            <span class="badge">
              Статус: {{ app.status }}
            </span>

            <div style="margin-top:10px">
              <button class="secondary" @click="openChat(app)">
                Відкрити чат
              </button>
            </div>
          </div>

          <button class="danger" @click="deleteApplication(app.id)">
            Видалити
          </button>
        </div>
      </div>

      <div class="panel" id="buyer-chat">
        <h2>
          Чат з менеджером
          <span v-if="selectedApplication">
            • {{ getCarById(selectedApplication.car_id)?.brand }}
            {{ getCarById(selectedApplication.car_id)?.model }}
          </span>
        </h2>

        <div v-if="applications.length === 0" class="warning">
          Спочатку створіть заявку на авто.
        </div>

        <div v-else-if="!selectedApplication" class="warning">
          Оберіть заявку та натисніть «Відкрити чат».
        </div>

        <div v-else>
          <div v-if="getCarById(selectedApplication.car_id)">
            <h3>
              {{ getCarById(selectedApplication.car_id).brand }}
              {{ getCarById(selectedApplication.car_id).model }}
            </h3>

            <p class="hint">
              Рік: {{ getCarById(selectedApplication.car_id).year }} •
              Ціна: {{ getCarById(selectedApplication.car_id).price }} $ •
              Пробіг: {{ getCarById(selectedApplication.car_id).mileage }} км
            </p>
          </div>

          <div class="chat-thread">
            <div
              v-for="msg in currentChatMessages"
              :key="msg.id"
              :class="[
                'chat-bubble',
                msg.user_id === currentUserId ? 'buyer-bubble' : 'manager-bubble'
              ]"
            >
              {{ msg.text }}

              <button
                v-if="msg.user_id === currentUserId"
                class="chat-delete-small"
                @click="deleteMessage(msg.id)"
              >
                ×
              </button>
            </div>
          </div>

          <textarea
            v-model="chatReplies[selectedApplication.car_id]"
            placeholder="Напишіть відповідь менеджеру"
          ></textarea>

          <button @click="replyToManager(selectedApplication.car_id)">
            Надіслати повідомлення
          </button>
        </div>
      </div>
    </section>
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
const chatReplies = ref({})
const selectedApplication = ref(null)

const currentUserId = auth.user?.id

const currentChatMessages = computed(() => {
  if (!selectedApplication.value) return []

  return messages.value
    .filter(msg => msg.car_id === selectedApplication.value.car_id)
    .sort((a, b) => a.id - b.id)
})

function getCarById(carId) {
  return cars.value.find(car => car.id === carId)
}

function openChat(app) {
  selectedApplication.value = app

  const chatSection = document.getElementById('buyer-chat')

  if (chatSection) {
    chatSection.scrollIntoView({
      behavior: 'smooth'
    })
  }
}

async function loadCars() {
  try {
    cars.value = (await api.get('/cars/')).data
  } catch (e) {
    console.log('Помилка авто', e)
  }
}

async function loadApplications() {
  try {
    applications.value = (await api.get('/applications/')).data

    if (!selectedApplication.value && applications.value.length > 0) {
      selectedApplication.value = applications.value[0]
    }
  } catch (e) {
    console.log('Помилка заявок', e)
  }
}

async function loadMessages() {
  try {
    messages.value = []

    for (const app of applications.value) {
      const res = await api.get(`/messages/${app.car_id}`)
      messages.value.push(...res.data)
    }
  } catch (e) {
    console.log('Помилка повідомлень', e)
  }
}

async function replyToManager(carId) {
  const text = chatReplies.value[carId]

  if (!text) {
    alert('Напишіть відповідь')
    return
  }

  await api.post('/messages/', {
    car_id: carId,
    text: `Покупець: ${text}`
  })

  chatReplies.value[carId] = ''
  await loadMessages()
}

async function deleteApplication(id) {
  if (confirm('Видалити заявку?')) {
    await api.delete(`/applications/${id}`)
    await loadApplications()
    await loadMessages()
  }
}

async function deleteMessage(id) {
  if (confirm('Видалити повідомлення?')) {
    await api.delete(`/messages/${id}`)
    await loadMessages()
  }
}

onMounted(async () => {
  await loadCars()
  await loadApplications()
  await loadMessages()
})
</script>