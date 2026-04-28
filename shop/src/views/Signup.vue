<template>
  <div class="auth">

    <h2>Signup</h2>

    <input v-model="name" placeholder="Username" />
    <input v-model="email" placeholder="Email" />
    <input v-model="password" type="password" placeholder="Password" />
    <input v-model="confirmPassword" type="password" placeholder="Confirm Password" />

    <button @click="handleSignup" :disabled="loading">
      {{ loading ? "Signing up..." : "Signup" }}
    </button>

    <p>
      Already have an account?
      <router-link to="/login">Login</router-link>
    </p>

  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { API } from '../config'

const router = useRouter()

const name = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const loading = ref(false)

const handleSignup = async () => {
  // ✅ Validation
  if (!name.value || !email.value || !password.value || !confirmPassword.value) {
    alert("Fill all fields")
    return
  }

  if (password.value !== confirmPassword.value) {
    alert("Passwords do not match")
    return
  }

  try {
    loading.value = true

    const res = await fetch(API.SIGNUP, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        username: name.value,
        email: email.value,
        password: password.value
      })
    })

    const data = await res.json()

    if (res.ok) {
      alert("Signup successful ✅")
      router.push('/login')
    } else {
      alert(JSON.stringify(data))
    }

  } catch (err) {
    console.error(err)
    alert("Server error")
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth {
  max-width: 350px;
  margin: 50px auto;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

input {
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #ccc;
}

button {
  background: #10b981;
  color: white;
  padding: 10px;
  border-radius: 8px;
  border: none;
  cursor: pointer;
}

button:disabled {
  background: #9ca3af;
  cursor: not-allowed;
}
</style>