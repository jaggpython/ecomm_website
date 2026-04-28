<template>
    <nav class="nav">

        <!-- LEFT -->
        <router-link to="/" class="left">
            <img src="/logo.png" class="logo" />
            <span class="brand">ShopEasy</span>
        </router-link>

        <!-- HAMBURGER -->
        <div class="hamburger" @click="toggleMenu">
            ☰
        </div>

        <!-- SEARCH -->
        <div class="search">
            <input type="text" placeholder="Search products..." />
        </div>

        <!-- RIGHT MENU -->
        <div class="right" :class="{ active: menuOpen }">

            <!-- Mobile Search -->
            <input v-if="menuOpen" class="mobile-search" type="text" placeholder="Search..." />

            <router-link to="/" class="link" active-class="active">Home</router-link>
            <router-link to="/about" class="link" active-class="active">About</router-link>
            <router-link to="/contact" class="link" active-class="active">
                Contact
            </router-link>

            <!-- ✅ AUTH (FIXED) -->
            <template v-if="!isLoggedIn">
                <router-link to="/login" class="link">Login</router-link>
                <router-link to="/signup" class="link">Signup</router-link>
            </template>

            <template v-else>
                <button class="btn logout" @click="logoutUser">Logout</button>
            </template>
            <router-link to="/cart" class="cart">
                🛒
                <span class="badge">{{ cart.items.length }}</span>
            </router-link>

        </div>

    </nav>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { cart } from '../store/cart'
import { isLoggedIn, logoutUser } from '../store/auth'

const menuOpen = ref(false)

const toggleMenu = () => {
    menuOpen.value = !menuOpen.value
}
</script>

<style scoped>
.nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 25px;
    background: #111827;
    color: white;
    position: sticky;
    top: 0;
    z-index: 1000;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

/* LEFT */
.left {
    display: flex;
    align-items: center;
    gap: 10px;
    text-decoration: none;
    color: white;
}

.logo {
    width: 35px;
}

.brand {
    font-size: 18px;
    font-weight: 600;
}

/* SEARCH */
.search {
    flex: 1;
    display: flex;
    justify-content: center;
}

.search input {
    width: 320px;
    padding: 8px 12px;
    border-radius: 20px;
    border: none;
    outline: none;
    background: #f3f4f6;
}

/* RIGHT */
.right {
    display: flex;
    align-items: center;
    gap: 15px;
}

/* LINKS */
.link {
    color: #d1d5db;
    text-decoration: none;
    font-weight: 500;
}

.link:hover {
    color: white;
}

.active {
    color: white;
    border-bottom: 2px solid #3b82f6;
}

/* CART */
.cart {
    position: relative;
    font-size: 18px;
}

.badge {
    position: absolute;
    top: -8px;
    right: -10px;
    background: #ef4444;
    font-size: 11px;
    padding: 2px 6px;
    border-radius: 50%;
}

/* BUTTON */
.btn {
    padding: 6px 12px;
    border-radius: 20px;
    border: none;
    cursor: pointer;
}

.logout {
    background: #ef4444;
    color: white;
}

/* HAMBURGER */
.hamburger {
    display: none;
    font-size: 22px;
    cursor: pointer;
}

/* 📱 MOBILE */
@media (max-width: 768px) {

  .hamburger {
    display: block;
    font-size: 24px;
  }

  .search {
    display: none;
  }

  /* 🔥 Dropdown Menu */
  .right {
    position: absolute;
    top: 65px;
    right: 10px;
    width: 240px;

    background: rgba(17, 24, 39, 0.95);
    backdrop-filter: blur(10px);

    flex-direction: column;
    padding: 18px;
    border-radius: 14px;

    box-shadow: 0 10px 30px rgba(0,0,0,0.3);

    display: none;
    gap: 14px;

    /* Animation */
    transform: translateY(-10px);
    opacity: 0;
    transition: all 0.3s ease;
  }

  .right.active {
    display: flex;
    transform: translateY(0);
    opacity: 1;
  }

  /* 🔍 Search */
  .mobile-search {
    width: 100%;
    padding: 10px;
    border-radius: 10px;
    border: none;
    outline: none;
    background: #f3f4f6;
    font-size: 14px;
  }

  /* 🔗 Links */
  .link {
    padding: 10px;
    border-radius: 8px;
    color: #d1d5db;
    transition: 0.3s;
  }

  .link:hover {
    background: #1f2937;
    color: white;
  }

  /* 🛒 Cart */
  .cart {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #1f2937;
    padding: 10px;
    border-radius: 8px;
  }

  /* 🔘 Buttons */
  .btn {
    width: 100%;
    padding: 10px;
    border-radius: 10px;
    font-weight: 500;
  }

  .login {
    background: #3b82f6;
  }

  .signup {
    background: #10b981;
  }

  .logout {
    background: #ef4444;
  }
}
</style>