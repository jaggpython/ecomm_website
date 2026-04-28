import { reactive } from 'vue'

export const cart = reactive({
  items: [] as any[],

  add(product: any) {
    const item = this.items.find(i => i.id === product.id)

    if (item) {
      item.quantity++
    } else {
      this.items.push({ ...product, quantity: 1 })
    }
  },

  remove(id: number) {
    this.items = this.items.filter(i => i.id !== id)
  },

  increase(id: number) {
    const item = this.items.find(i => i.id === id)
    if (item) item.quantity++
  },

  decrease(id: number) {
    const item = this.items.find(i => i.id === id)
    if (item) {
      if (item.quantity > 1) {
        item.quantity--
      } else {
        this.remove(id)
      }
    }
  }
})