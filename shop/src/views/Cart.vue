<template>
  <div class="cart-page">

    <h2 class="title">🛒 Your Cart</h2>

    <!-- Empty -->
    <div v-if="cart.items.length === 0" class="empty">
      <p>Your cart is empty 😔</p>
    </div>

    <!-- Cart Content -->
    <div v-else class="cart-container">

      <!-- LEFT: ITEMS -->
      <div class="items">
        <div
  v-for="item in cart.items"
  :key="item.id"
  class="card"
>
  <img :src="item.image" />

  <div class="info">
    <h3>{{ item.title }}</h3>

    <p class="price">
      ₹ {{ item.price }}
    </p>

    <!-- 🔥 Quantity Controls -->
    <div class="qty">
      <button @click="decrease(item.id)">−</button>
      <span>{{ item.quantity }}</span>
      <button @click="increase(item.id)">+</button>
    </div>

    <p class="subtotal">
      Subtotal: ₹ {{ item.price * item.quantity }}
    </p>

    <button class="remove" @click="remove(item.id)">
      Remove
    </button>
  </div>
</div>
      </div>

      <!-- RIGHT: PRICE DETAILS -->
      <div class="price-box">

        <h3 class="heading">PRICE DETAILS</h3>

        <div class="row">
          <span>Price ({{ totalItems }} item)</span>
          <span>₹{{ totalPrice }}</span>
        </div>

        <div class="row green">
          <span>Discount</span>
          <span>- ₹{{ discount }}</span>
        </div>

        <div class="row green">
          <span>Coupons for you</span>
          <span>- ₹{{ coupon }}</span>
        </div>

        <div class="row">
          <span>Platform Fee</span>
          <span>₹{{ fee }}</span>
        </div>

        <hr />

        <div class="row total">
          <span>Total Amount</span>
          <span>₹{{ finalTotal }}</span>
        </div>

        <p class="save">
          You will save ₹{{ discount + coupon }} on this order
        </p>

        <button class="checkout">Proceed to Checkout</button>

      </div>

    </div>

  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { cart } from '../store/cart'

// Remove item
const remove = (id: number): void => {
  cart.remove(id)
}

const increase = (id: number) => {
  cart.increase(id)
}

const decrease = (id: number) => {
  cart.decrease(id)
}

// Total items
const totalItems = computed(() =>
  cart.items.reduce((sum, i) => sum + i.quantity, 0)
)

// Total price
const totalPrice = computed(() =>
  cart.items.reduce((sum, i) => sum + i.price * i.quantity, 0)
)

// Fake discount logic (for UI demo)
const discount = computed(() =>
  Math.floor(totalPrice.value * 0.1)
)

const coupon = 14
const fee = 7

// Final total
const finalTotal = computed(() =>
  totalPrice.value - discount.value - coupon + fee
)


</script>

<style scoped>
.cart-page {
  padding: 20px;
}

/* Title */
.title {
  font-size: 24px;
  margin-bottom: 20px;
}

/* Empty */
.empty {
  text-align: center;
  margin-top: 40px;
  font-size: 18px;
  color: #6b7280;
}

/* Layout */
.cart-container {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 20px;
}

/* Items */
.items {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

/* Card */
.card {
  display: flex;
  gap: 15px;
  background: white;
  padding: 15px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0,0,0,0.1);
}

/* Image */
.card img {
  width: 100px;
  height: 100px;
  object-fit: cover;
  border-radius: 10px;
}

/* Info */
.info h3 {
  margin-bottom: 5px;
}

.price {
  color: #10b981;
  font-weight: 600;
  margin-bottom: 10px;
}

/* Remove */
button {
  background: #ef4444;
  color: white;
  padding: 6px 10px;
  border-radius: 6px;
  border: none;
  cursor: pointer;
}

/* PRICE BOX */
.price-box {
  background: white;
  padding: 20px;
  border-radius: 12px;
  height: fit-content;
  box-shadow: 0 6px 18px rgba(0,0,0,0.1);
}

.heading {
  font-size: 14px;
  font-weight: 600;
  color: #6b7280;
  margin-bottom: 15px;
}

.row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
  font-size: 14px;
}

.green {
  color: #388e3c;
}

.total {
  font-weight: bold;
  font-size: 18px;
  margin-top: 10px;
}

.save {
  margin-top: 10px;
  color: #388e3c;
  font-weight: 500;
}

/* Checkout */
.checkout {
  width: 100%;
  background: #2563eb;
  padding: 10px;
  border-radius: 8px;
  margin-top: 15px;
}

/* Quantity */
.qty {
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 10px 0;
}

.qty button {
  background: #e5e7eb;
  border: none;
  padding: 5px 10px;
  border-radius: 6px;
  cursor: pointer;
  font-size: 16px;
}

.qty span {
  font-weight: 600;
  min-width: 20px;
  text-align: center;
}

/* Subtotal */
.subtotal {
  font-size: 14px;
  color: #374151;
  margin-bottom: 8px;
}

/* Remove button */
.remove {
  background: #ef4444;
}

/* 📱 Mobile */
@media (max-width: 768px) {
  .cart-container {
    grid-template-columns: 1fr;
  }

  .card {
    flex-direction: column;
    align-items: center;
    text-align: center;
  }

  .card img {
    width: 120px;
    height: 120px;
  }
}
</style>