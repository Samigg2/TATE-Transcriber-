import { createRouter, createWebHistory } from 'vue-router'
import Home from './views/Home.vue'
import Transcription from './views/Transcription.vue'
import Translation from './views/Translation.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: {
      title: 'Home - Transcriber'
    }
  },
  {
    path: '/transcription',
    name: 'Transcription',
    component: Transcription,
    meta: {
      title: 'Transcription - Transcriber'
    }
  },
  {
    path: '/translation',
    name: 'Translation',
    component: Translation,
    meta: {
      title: 'Translation - Transcriber'
    }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Update page title
router.beforeEach((to, from, next) => {
  document.title = to.meta.title || 'Transcriber'
  next()
})

export default router 