<template>
  <div class="slider">

    <!-- Slide -->
    <div class="slide">
      <img :src="images[current]" class="slide-img" />

      <!-- Overlay Content -->
      <div class="overlay">
        <h2>Big Sale 🎉</h2>
        <p>Up to 50% OFF on top brands</p>
        <button class="shop-btn">Shop Now</button>
      </div>
    </div>

    <!-- Buttons -->
    <button class="nav-btn prev" @click="prev">‹</button>
    <button class="nav-btn next" @click="next">›</button>

    <!-- Dots -->
    <div class="dots">
      <span
        v-for="(img, index) in images"
        :key="index"
        :class="{ active: index === current }"
        @click="current = index"
      ></span>
    </div>

  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'

const images = [
  "https://images.unsplash.com/photo-1607083206869-4c7672e72a8a",
  "https://images.unsplash.com/photo-1523275335684-37898b6baf30",
  "https://images.unsplash.com/photo-1512436991641-6745cdb1723f"
]

const current = ref(0)

const next = () => {
  current.value = (current.value + 1) % images.length
}

const prev = () => {
  current.value = (current.value - 1 + images.length) % images.length
}

onMounted(() => {
  setInterval(next, 4000)
})
</script>

<style scoped>
.slider {
  position: relative;
  width: 100%;
  height: 320px;
  overflow: hidden;
  border-radius: 15px;
  box-shadow: 0 8px 25px rgba(0,0,0,0.15);
}

/* Slide */
.slide {
  position: relative;
  width: 100%;
  height: 100%;
}

.slide-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

/* 🔥 Overlay */
.overlay {
  position: absolute;
  top: 0;
  left: 0;
  height: 100%;
  width: 100%;
  background: linear-gradient(to right, rgba(0,0,0,0.6), transparent);
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 40px;
  color: white;
}

.overlay h2 {
  font-size: 28px;
  margin-bottom: 10px;
}

.overlay p {
  font-size: 16px;
  margin-bottom: 15px;
}

/* CTA Button */
.shop-btn {
  background: #f59e0b;
  color: black;
  border: none;
  padding: 10px 18px;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  width: fit-content;
}

.shop-btn:hover {
  background: #fbbf24;
}

/* Buttons */
.nav-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(0,0,0,0.5);
  border: none;
  color: white;
  font-size: 22px;
  padding: 10px 14px;
  border-radius: 50%;
  cursor: pointer;
  transition: 0.3s;
}

.nav-btn:hover {
  background: rgba(0,0,0,0.8);
}

.prev { left: 15px; }
.next { right: 15px; }

/* Dots */
.dots {
  position: absolute;
  bottom: 12px;
  width: 100%;
  text-align: center;
}

.dots span {
  width: 10px;
  height: 10px;
  background: white;
  display: inline-block;
  margin: 4px;
  border-radius: 50%;
  opacity: 0.4;
  cursor: pointer;
  transition: 0.3s;
}

.dots span.active {
  opacity: 1;
  transform: scale(1.2);
}

/* 📱 Responsive */
@media (max-width: 768px) {
  .slider {
    height: 220px;
  }

  .overlay {
    padding: 20px;
  }

  .overlay h2 {
    font-size: 20px;
  }

  .overlay p {
    font-size: 13px;
  }
}
</style>