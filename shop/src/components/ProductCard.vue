<template>
  <div class="card">

    <!-- Image -->
    <div class="img-container" ref="imgContainer">
      <router-link :to="`/product/${product.id}`">
        <img :src="product.image" ref="productImg" />
      </router-link>

      <span class="wishlist">♡</span>
    </div>

    <!-- Content -->
    <div class="content">
      <h3 class="title">{{ product.title }}</h3>

      <div class="rating">
        <span class="stars" :style="{ '--rating-width': ratingWidth }"></span>
        <span class="rating-text">(4.5)</span>
      </div>

      <p class="price">₹ {{ product.price }}</p>

      <button class="btn" @click="handleAddToCart" :disabled="loading">
        {{ loading ? "Adding..." : "🛒 Add to Cart" }}
      </button>
    </div>

  </div>

  <!-- Flying Image -->
  <img v-if="flying" :src="product.image" class="flying-img" ref="flyingImg" />

  <!-- Toast -->
  <div class="toast" :class="{ show: showToast }">
    Item added to cart ✅
  </div>
</template>

<script setup lang="ts">
import { ref, computed, nextTick } from 'vue'
import { cart } from '../store/cart'
import type { Product } from '../types/product'
import { API } from '../config'

const props = defineProps<{ product: Product }>()

const showToast = ref(false)
const flying = ref(false)

const productImg = ref<HTMLElement | null>(null)
const flyingImg = ref<HTMLElement | null>(null)

/* ================= ADD TO CART ================= */
const loading = ref(false)

const handleAddToCart = async (): Promise<void> => {
  if (loading.value) return

  try {
    const token = localStorage.getItem("token")

    if (!token) {
      alert("Please login first")
      return
    }

    loading.value = true

    // 🔥 API CALL
    const res = await fetch(`${API.CART}add/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": `Bearer ${token}`
      },
      body: JSON.stringify({
        product_id: props.product.id
      })
    })

    const data = await res.json()

    if (!res.ok) {
      throw new Error(data.error || "Failed to add to cart")
    }

    // ✅ Update local UI cart (optional)
    cart.add(props.product)

    // ================= ANIMATION =================
    flying.value = true
    await nextTick()

    const img = productImg.value
    const fly = flyingImg.value

    if (img && fly) {
      const rect = img.getBoundingClientRect()

      fly.style.top = rect.top + "px"
      fly.style.left = rect.left + "px"

      const cartX = window.innerWidth - 50
      const cartY = 30

      setTimeout(() => {
        fly.style.top = cartY + "px"
        fly.style.left = cartX + "px"
        fly.style.width = "30px"
        fly.style.height = "30px"
        fly.style.opacity = "0.5"
      }, 50)

      setTimeout(() => {
        flying.value = false
      }, 800)
    }

    // ================= TOAST =================
    showToast.value = true
    setTimeout(() => (showToast.value = false), 2000)

  } catch (err: any) {
    console.error(err)
    alert(err.message || "Server error")
  } finally {
    loading.value = false
  }
}

/* ================= RATING ================= */
const rating = 4.5
const ratingWidth = computed(() => `${(rating / 5) * 100}%`)
</script>

<style scoped>
/* ================= CARD ================= */
.card {
  border-radius: 16px;
  overflow: hidden;
  background: white;
  box-shadow: 0 10px 25px rgba(0,0,0,0.08);
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  cursor: pointer;
}

.card:hover {
  transform: translateY(-8px);
  box-shadow: 0 18px 40px rgba(0,0,0,0.15);
}

/* ================= IMAGE ================= */
.img-container {
  position: relative;
  width: 100%;
  height: 200px;
  overflow: hidden;
  background: #f9fafb;
}

.img-container img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.4s ease;
}

.card:hover img {
  transform: scale(1.1);
}

/* ================= WISHLIST ================= */
.wishlist {
  position: absolute;
  top: 12px;
  right: 12px;
  background: white;
  padding: 6px 9px;
  border-radius: 50%;
  font-size: 14px;
  cursor: pointer;
  box-shadow: 0 4px 10px rgba(0,0,0,0.15);
  transition: 0.3s;
}

.wishlist:hover {
  background: #ef4444;
  color: white;
  transform: scale(1.1);
}

/* ================= CONTENT ================= */
.content {
  padding: 16px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.title {
  font-size: 15px;
  font-weight: 600;
  margin-bottom: 6px;
  color: #111827;
}

/* ================= RATING ================= */
.rating {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 8px;
}

.stars {
  position: relative;
  display: inline-block;
  font-size: 14px;
}

.stars::before {
  content: "★★★★★";
  color: #d1d5db;
}

.stars::after {
  content: "★★★★★";
  position: absolute;
  left: 0;
  top: 0;
  width: var(--rating-width);
  overflow: hidden;
  color: #facc15;
}

.rating-text {
  font-size: 12px;
  color: #6b7280;
}

/* ================= PRICE ================= */
.price {
  font-size: 18px;
  font-weight: bold;
  color: #2563eb;
  margin-bottom: 12px;
}

/* ================= BUTTON ================= */
.btn {
  margin-top: auto;
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, #3b82f6, #2563eb);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(37,99,235,0.4);
}

.btn:active {
  transform: scale(0.96);
}

/* ================= TOAST ================= */
.toast {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: #111827;
  color: white;
  padding: 12px 18px;
  border-radius: 6px;
  opacity: 0;
  transform: translateY(20px);
  transition: 0.4s;
}

.toast.show {
  opacity: 1;
  transform: translateY(0);
}

/* ================= FLYING IMAGE ================= */
.flying-img {
  position: fixed;
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 8px;
  pointer-events: none;
  z-index: 3000;
  transition: all 0.8s cubic-bezier(.65,-0.35,.35,1.35);
}

/* ================= MOBILE ================= */
@media (max-width: 768px) {
  .img-container {
    height: 160px;
  }

  .title {
    font-size: 14px;
  }

  .price {
    font-size: 16px;
  }

  .btn {
    padding: 10px;
    font-size: 13px;
  }
}
</style>