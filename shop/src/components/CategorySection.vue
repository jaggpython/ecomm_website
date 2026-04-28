<template>
  <section class="categories">

    <div class="header">
      <h2>Shop by Category</h2>
      <p>Explore trending collections</p>
    </div>

    <div class="grid">
      <router-link
        v-for="cat in categories"
        :key="cat.id"
        class="card"
        :to="`/?category=${cat.name}`"
      >
        <img :src="cat.image" />

        <div class="overlay">
          <h3>{{ cat.name }}</h3>
          <span>Explore →</span>
        </div>
      </router-link>
    </div>

  </section>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { API } from '../config'

interface Category {
  id: number
  name: string
  image: string
}

const categories = ref<Category[]>([])
const loading = ref(false)

const fetchCategories = async () => {
  try {
    loading.value = true

    const res = await fetch(API.CATEGORIES)
    const data = await res.json()

    categories.value = data

  } catch (err) {
    console.error(err)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchCategories()
})
</script>

<style scoped>
.categories {
  margin-top: 40px;
}

/* HEADER */
.header {
  margin-bottom: 20px;
}

.header h2 {
  font-size: 24px;
  font-weight: 700;
  color: #111827;
}

.header p {
  font-size: 14px;
  color: #6b7280;
}

/* GRID */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 20px;
}

/* CARD */
.card {
  position: relative;
  border-radius: 16px;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.4s ease, box-shadow 0.4s ease;
  box-shadow: 0 6px 18px rgba(0,0,0,0.1);
}

/* IMAGE */
.card img {
  width: 100%;
  height: 180px;
  object-fit: cover;
  transition: transform 0.5s ease;
}

/* OVERLAY */
.overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to top, rgba(0,0,0,0.6), transparent);
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  padding: 15px;
  color: white;
}

/* TEXT */
.overlay h3 {
  font-size: 18px;
  margin-bottom: 5px;
}

.overlay span {
  font-size: 13px;
  opacity: 0.9;
}

/* HOVER EFFECT */
.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 25px rgba(0,0,0,0.2);
}

.card:hover img {
  transform: scale(1.1);
}

/* 📱 MOBILE */
@media (max-width: 768px) {
  .header h2 {
    font-size: 20px;
  }

  .card img {
    height: 150px;
  }
}
</style>