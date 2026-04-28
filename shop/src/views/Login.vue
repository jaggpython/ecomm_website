<template>
  <div class="auth">

    <h2>Login</h2>

    <input v-model="username" placeholder="Username" />
    <input v-model="password" type="password" placeholder="Password" />

    <!-- <button @click="handleLogin">Login</button> -->
    <button @click="handleLogin" :disabled="loading">
        {{ loading ? "Logging in..." : "Login" }}
    </button>

    <p>
      Don't have an account?
      <router-link to="/signup">Signup</router-link>
    </p>

  </div>
</template>

<script setup lang="ts">

import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { loginUser } from '../store/auth'
import { API } from '../config'

const router = useRouter()

const username = ref('')
const password = ref('')
const loading = ref(false)

const handleLogin = async () => {
  if (!username.value || !password.value) {
    alert("Fill all fields")
    return
  }

  try {
    loading.value = true

    const res = await fetch(API.LOGIN, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        username: username.value,
        password: password.value
      })
    })

    const data = await res.json()

    if (!res.ok) {
      throw new Error(data.error || "Login failed")
    }

    // ✅ Store tokens
    localStorage.setItem("token", data.access)
    localStorage.setItem("refresh", data.refresh)
    localStorage.setItem("username", data.username)

    // ✅ Update auth state
    loginUser(data.access)

    // ✅ Redirect
    router.push('/')

  } catch (err: any) {
    console.error(err)
    alert(err.message || "Server error")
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
  background: #2563eb;
  color: white;
  padding: 10px;
  border-radius: 8px;
  border: none;
}
</style>