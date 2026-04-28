<script setup lang="ts">
import { ref, onMounted } from 'vue'
import ProductCard from '../components/ProductCard.vue'
import HeroSlider from '../components/HeroSlider.vue'
import CategorySection from '../components/CategorySection.vue'
import About from '../views/About.vue'
import Contact from './Contact.vue'
import { API } from '../config'
import type { Product } from '../types/product'

// 🔥 State
const products = ref<Product[]>([])
const next = ref<string | null>(null)
const loading = ref(false)

// 🚀 Fetch Products
const fetchProducts = async (url = API.PRODUCTS) => {
  if (loading.value || !url) return

  try {
    loading.value = true

    const res = await fetch(url)
    const data = await res.json()

    // ✅ append products (pagination)
    products.value = [...products.value, ...data.results]
    next.value = data.next

  } catch (err) {
    console.error(err)
  } finally {
    loading.value = false
  }
}

// 🚀 Initial load (only 10 items)
onMounted(() => {
  fetchProducts()
})
</script>

<template>
  <div class="home">

    <!-- 🔥 Slider -->
    <HeroSlider />

    <!-- 🧩 Categories -->
    <CategorySection />

    <!-- 🛍️ Products -->
    <div class="section">
      <h2 class="title">Featured Products</h2>

      <div class="grid">
        <ProductCard
          v-for="p in products"
          :key="p.id"
          :product="p"
        />
      </div>

      <!-- ⏳ Loading -->
      <p v-if="loading" class="loading">Loading...</p>

      <!-- 🔥 Load More Button -->
      <div class="load-more">
        <button v-if="next && !loading" @click="fetchProducts(next)">
          Load More
        </button>
      </div>
    </div>

    <About />
    <Contact />

  </div>
</template>

<style scoped>
.home {
  margin-top: 15px;
}

.section {
  margin-top: 30px;
}

.title {
  font-size: 22px;
  font-weight: 600;
  margin-bottom: 20px;
  color: #111827;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 20px;
}

/* Loading */
.loading {
  text-align: center;
  margin: 15px;
  color: #6b7280;
}

/* Load More */
.load-more {
  text-align: center;
  margin-top: 20px;
}

.load-more button {
  padding: 10px 20px;
  background: #2563eb;
  color: white;
  border-radius: 8px;
  border: none;
  cursor: pointer;
}

.load-more button:hover {
  background: #1d4ed8;
}

@media (max-width: 768px) {
  .home {
    margin-top: 10px;
  }

  .title {
    font-size: 18px;
  }
}
</style>