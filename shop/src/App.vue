<script setup lang="ts">
import { RouterView } from 'vue-router'
import Navbar from './components/Navbar.vue'
import Footer from './components/Footer.vue'
import Chatbot from './components/Chatbot.vue'

// 🔥 Import global toast state
import { showToast, toastMessage, toastType } from './store/toast'

</script>

<template>
  <Navbar />
  <main class="container">
    <RouterView />
  </main>
  <!-- ✅ Footer added -->
  <Footer />

  <!-- ✅ Chatbot -->
  <Chatbot />

   <!-- 🔥 GLOBAL TOAST -->
  <Teleport to="body">
    <div class="toast" :class="[showToast ? 'show' : '', toastType]">
      {{ toastMessage }}
    </div>
  </Teleport>
</template>

<style scoped>
.container {
  padding: 20px;
}
</style>