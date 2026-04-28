import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import ProductDetails from '../views/ProductDetails.vue'
import About from '../views/About.vue'
// ✅ FIXED PATH
import Home from '../views/Home.vue'
import Cart from '../views/Cart.vue'
import Login from '../views/Login.vue'
import Signup from '../views/Signup.vue'
import Contact from '../views/Contact.vue'
import ProductDetail from '../views/ProductDetails.vue'

const routes: Array<RouteRecordRaw> = [
  { path: '/', component: Home },
  { path: '/cart', component: Cart },
  { path: '/product/:id', component: ProductDetails },
  { path: '/about', component: About },
  { path: '/login', component: Login },
  { path: '/signup', component: Signup },
  { path: '/contact', component: Contact },
  { path: '/product/:id', component: ProductDetail },
  
]

export default createRouter({
  history: createWebHistory(),
  routes
})