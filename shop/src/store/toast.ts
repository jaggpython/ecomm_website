import { ref } from 'vue'

export const toastMessage = ref('')
export const showToast = ref(false)
export const toastType = ref<'success' | 'error'>('success')

export const triggerToast = (
  msg: string,
  type: 'success' | 'error' = 'success'
) => {
  toastMessage.value = msg
  toastType.value = type
  showToast.value = true

  setTimeout(() => {
    showToast.value = false
  }, 2500)
}