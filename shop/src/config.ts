const BASE_URL = "http://127.0.0.1:8000/api"

// 🔐 Auth APIs
export const API = {
  LOGIN: `${BASE_URL}/auth/login/`,
  SIGNUP: `${BASE_URL}/auth/signup/`,

  // 🛍️ Products
  PRODUCTS: `${BASE_URL}/products/`,

  // 📂 Categories
  CATEGORIES: `${BASE_URL}/categories/`,

  // 🛒 Cart
  CART: `${BASE_URL}/cart/`,
}