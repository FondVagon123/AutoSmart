import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Catalog from '../views/Catalog.vue'
import CarDetail from '../views/CarDetail.vue'
import Login from '../views/Login.vue'
import Manager from '../views/Manager.vue'
import Buyer from '../views/Buyer.vue'
import CompareView from '../views/CompareView.vue'

export default createRouter({
  history: createWebHistory(),

  routes: [
    { path: '/', component: Home },
    { path: '/catalog', component: Catalog },
    { path: '/car/:id', component: CarDetail },
    { path: '/login', component: Login },
    { path: '/manager', component: Manager },
    { path: '/buyer', component: Buyer },

    { 
      path: '/compare',
      component: CompareView
    },
  ]
})
