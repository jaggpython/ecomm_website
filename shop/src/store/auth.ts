import { ref } from 'vue'

export const isLoggedIn = ref(!!localStorage.getItem("token"))

export const loginUser = (token: string) => {
  localStorage.setItem("token", token)
  isLoggedIn.value = true
}

export const logoutUser = () => {
  localStorage.clear()
  isLoggedIn.value = false
}