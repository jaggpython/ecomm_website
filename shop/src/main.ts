import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'

import App from './App.vue'
import router from './router'

const app = createApp(App)

app.use(createPinia()) // ✅ Pinia setup
app.use(router)        // ✅ Router setup

app.mount('#app')