<template>
  <div class="contact">

    <!-- Header -->
    <div class="header">
      <h1>Contact Us</h1>
      <p>We’d love to hear from you 💬</p>
    </div>

    <div class="container">

      <!-- LEFT: FORM -->
      <div class="form-box">
        <h2>Send Message</h2>

        <input v-model="name" placeholder="Your Name" />
        <input v-model="email" placeholder="Your Email" />
        <textarea v-model="message" placeholder="Your Message"></textarea>

        <button @click="sendMessage">Send Message</button>
      </div>

      <!-- RIGHT: INFO -->
      <div class="info-box">
        <h2>Contact Info</h2>

        <p>📧 support@shopeasy.com</p>
        <p>📞 +91 9876543210</p>
        <p>📍 Bangalore, India</p>

        <div class="social">
          <span>🌐</span>
          <span>📘</span>
          <span>📸</span>
          <span>🐦</span>
        </div>
      </div>

    </div>

  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const name = ref('')
const email = ref('')
const message = ref('')

const sendMessage = () => {
  if (!name.value || !email.value || !message.value) {
    alert("Please fill all fields")
    return
  }

  alert("Message sent successfully! ✅")

  name.value = ''
  email.value = ''
  message.value = ''
}
</script>

<style scoped>
.contact {
  padding: 20px;
}

/* Header */
.header {
  text-align: center;
  margin-bottom: 30px;
}

.header h1 {
  font-size: 28px;
  color: #111827;
}

.header p {
  color: #6b7280;
}

/* Layout */
.container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

/* Form */
.form-box {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.1);
}

.form-box h2 {
  margin-bottom: 15px;
}

input, textarea {
  width: 100%;
  padding: 10px;
  margin-bottom: 10px;
  border-radius: 8px;
  border: 1px solid #ccc;
}

textarea {
  height: 100px;
  resize: none;
}

button {
  width: 100%;
  background: #2563eb;
  color: white;
  padding: 10px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
}

/* Info */
.info-box {
  background: #111827;
  color: white;
  padding: 20px;
  border-radius: 12px;
}

.info-box h2 {
  margin-bottom: 15px;
}

.info-box p {
  margin-bottom: 10px;
}

/* Social */
.social span {
  margin-right: 10px;
  font-size: 18px;
  cursor: pointer;
}

/* 📱 Mobile */
@media (max-width: 768px) {
  .container {
    grid-template-columns: 1fr;
  }
}
</style>