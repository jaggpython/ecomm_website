<template>
  <section class="about">

    <!-- Hero -->
    <div class="hero">
      <h1>About ShopEasy</h1>
      <p>Your one-stop destination for quality products at the best prices.</p>
    </div>

    <!-- Content -->
    <div class="content">

      <div class="card">
        <h2>Who We Are</h2>
        <p>
          ShopEasy is an online shopping platform designed to bring you the best
          products from trusted brands. We focus on quality, affordability, and
          seamless user experience.
        </p>
      </div>

      <div class="card">
        <h2>Our Mission</h2>
        <p>
          To make online shopping simple, fast, and enjoyable for everyone by
          providing a wide range of products and excellent customer service.
        </p>
      </div>

      <div class="card">
        <h2>Why Choose Us</h2>
        <ul>
          <li>✔ High-quality products</li>
          <li>✔ Fast delivery</li>
          <li>✔ Secure payments</li>
          <li>✔ Easy returns</li>
        </ul>
      </div>

    </div>

  </section>
</template>

<script setup lang="ts">
// no logic needed
</script>

<style scoped>
.about {
  padding: 30px 20px;
}

/* Hero */
.hero {
  text-align: center;
  margin-bottom: 40px;
}

.hero h1 {
  font-size: 32px;
  font-weight: bold;
  color: #111827;
}

.hero p {
  color: #6b7280;
  margin-top: 10px;
}

/* Content */
.content {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

/* Card */
.card {
  background: white;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.1);
  transition: 0.3s;
}

.card:hover {
  transform: translateY(-5px);
}

.card h2 {
  margin-bottom: 10px;
  color: #1f2937;
}

.card p,
.card li {
  color: #4b5563;
  font-size: 14px;
}

/* Mobile */
@media (max-width: 768px) {
  .hero h1 {
    font-size: 24px;
  }
}
</style>