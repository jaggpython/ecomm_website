<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { API } from '../config'
import type { Product } from '../types/product'

// ✅ GLOBAL TOAST
import { triggerToast } from '../store/toast'

const route = useRoute()
const router = useRouter()
const id = route.params.id

const product = ref<Product | null>(null)

// 🔥 Separate loading states
const pageLoading = ref(false)
const cartLoading = ref(false)

// 🚀 Fetch product
const fetchProduct = async () => {
  try {
    pageLoading.value = true

    const res = await fetch(`${API.PRODUCTS}${id}/`)

    if (!res.ok) throw new Error("Failed to fetch product")

    const data = await res.json()
    product.value = data

  } catch (err) {
    console.error(err)
    triggerToast("Failed to load product ❌", "error")
  } finally {
    pageLoading.value = false
  }
}

onMounted(fetchProduct)

// 🛒 Add to cart
const addToCart = async () => {
  if (!product.value || cartLoading.value) return

  try {
    const token = localStorage.getItem("token")

    if (!token) {
      triggerToast("Please login first ❌", "error")
      return
    }

    cartLoading.value = true

    const res = await fetch(`${API.CART}add/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`
      },
      body: JSON.stringify({
        product_id: product.value.id
      })
    })

    const data = await res.json()

    if (res.status === 401) {
      triggerToast("Session expired. Login again 🔐", "error")
      localStorage.clear()
      router.push('/login')
      return
    }

    if (!res.ok) {
      throw new Error(data.error || "Failed to add to cart")
    }

    triggerToast("Added to cart ✅", "success")

  } catch (err: any) {
    console.error(err)
    triggerToast(err.message || "Server error ❌", "error")
  } finally {
    cartLoading.value = false
  }
}
</script>

<template>
  <div class="details" v-if="product">

    <!-- Image -->
    <div class="image">
      <img :src="product.image" />
    </div>

    <!-- Info -->
    <div class="info">
      <h2>{{ product.title }}</h2>
      <p class="price">₹ {{ product.price }}</p>

      <button @click="addToCart" :disabled="cartLoading">
        {{ cartLoading ? "Adding..." : "Add to Cart" }}
      </button>
    </div>

  </div>

  <!-- Loading -->
  <p v-else-if="pageLoading">Loading...</p>

  <!-- Not found -->
  <p v-else>Product not found</p>

  <div class="toast" :class="[showToast ? 'show' : '', toastType]">
  {{ toastMessage }}
</div>
</template>

<style scoped>
.details {
  display: flex;
  gap: 40px;
  margin-top: 30px;
}

/* Image */
.image img {
  width: 350px;
  border-radius: 12px;
}

/* Info */
.info {
  max-width: 400px;
}

.price {
  font-size: 22px;
  color: #10b981;
  margin: 10px 0;
}

button {
  background: #2563eb;
  color: white;
  padding: 10px 15px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}

/* Mobile */
@media (max-width: 768px) {
  .details {
    flex-direction: column;
  }

  .image img {
    width: 100%;
  }
}
</style>