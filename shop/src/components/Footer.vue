<template>
  <footer class="footer">

    <div class="container">

      <!-- Brand -->
      <div class="section">
        <h2 class="logo">ShopEasy</h2>
        <p>Your one-stop shop for quality products at the best prices.</p>
      </div>

      <!-- Links -->
      <div class="section">
        <h3>Quick Links</h3>
        <router-link to="/">Home</router-link>
        <router-link to="/about">About</router-link>
        <router-link to="/cart">Cart</router-link>
      </div>

      <!-- Contact -->
      <div class="section">
        <h3>Contact</h3>
        <p>Email: support@shopeasy.com</p>
        <p>Phone: +91 9876543210</p>
      </div>

      <!-- Social -->
      <div class="section">
        <h3>Follow Us</h3>
        <div class="social">
          <span>🌐</span>
          <span>📘</span>
          <span>📸</span>
          <span>🐦</span>
        </div>
      </div>

    </div>

    <!-- Bottom -->
    <div class="bottom">
      © 2026 ShopEasy. All rights reserved.
    </div>

  </footer>
</template>

<script setup lang="ts">
// no logic needed
</script>

<style scoped>
.footer {
  background: #111827;
  color: #d1d5db;
  margin-top: 50px;
  padding-top: 30px;
}

/* Container */
.container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  padding: 0 20px;
}

/* Sections */
.section h2,
.section h3 {
  color: white;
  margin-bottom: 10px;
}

.section p {
  font-size: 14px;
  margin-bottom: 6px;
}

/* Links */
.section a {
  display: block;
  color: #9ca3af;
  text-decoration: none;
  margin-bottom: 5px;
}

.section a:hover {
  color: white;
}

/* Social */
.social span {
  margin-right: 10px;
  font-size: 18px;
  cursor: pointer;
}

/* Bottom */
.bottom {
  text-align: center;
  padding: 15px;
  margin-top: 20px;
  border-top: 1px solid #374151;
  font-size: 13px;
}
</style>