<template>
    <div>

        <!-- Floating Button -->
        <!-- <div class="chat-toggle" @click="toggleChat">
      💬
        </div> -->
        <div class="chat-toggle" @click="toggleChat">
            <img src="/bot.png" alt="chatbot" />
        </div>

        <!-- Chat Window -->
        <div v-if="open" class="chatbox">

            <!-- Header -->
            <div class="header">
                <span>ShopEasy Assistant 💬</span>
                <button @click="toggleChat">✕</button>
            </div>
        

            <!-- Messages -->
            <div class="messages">
                <div v-for="(msg, index) in messages" :key="index" :class="['msg', msg.type]">
                    {{ msg.text }}
                </div>
            </div>

            <div v-if="isTyping" class="msg bot typing">
            <span></span>
            <span></span>
            <span></span>
            </div>

            <!-- Input -->
            <div class="input-box">
                <input v-model="input" @keyup.enter="sendMessage" placeholder="Ask something..." />
                <button @click="sendMessage">Send</button>
            </div>

        </div>

    </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { cart } from '../store/cart'

const open = ref(false)
const input = ref('')
const isTyping = ref(false)

const messages = ref([
    { text: "Hi 👋 How can I help you?", type: "bot" }
])

const toggleChat = () => {
    open.value = !open.value
}

const sendMessage = () => {
    if (!input.value) return

    const userText = input.value
    messages.value.push({ text: userText, type: "user" })

    reply(userText)

    input.value = ''
}

// 🔥 Simple bot logic
const reply = (text: string) => {
  const msg = text.toLowerCase()

  let response = "Sorry, I didn't understand 🤔"

  if (msg.includes("hello") || msg.includes("hi")) {
    response = "Hello! 😊 How can I assist you?"
  } 
  else if (msg.includes("cart")) {
    response = `You have ${cart.items.length} items in your cart 🛒`
  } 
  else if (msg.includes("price")) {
    response = "Our products are affordable 💰 Check product cards!"
  } 
  else if (msg.includes("order")) {
    response = "Order feature coming soon 🚀"
  }

  // 🔥 Show typing
  isTyping.value = true

  setTimeout(() => {
    isTyping.value = false
    messages.value.push({ text: response, type: "bot" })
  }, 1000)
}
</script>

<style scoped>
/* Floating button */
/* .chat-toggle {
    position: fixed;
    bottom: 20px;
    right: 20px;
    background: #2563eb;
    color: white;
    padding: 12px;
    border-radius: 50%;
    cursor: pointer;
    font-size: 20px;
} */

.chat-toggle {
  position: fixed;
  bottom: 20px;
  right: 20px;
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: white;
  box-shadow: 0 6px 18px rgba(0,0,0,0.2);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: float 2s infinite ease-in-out;
}

.chat-toggle img {
  width: 35px;
  height: 35px;
}

@keyframes float {
  0% { transform: translateY(0); }
  50% { transform: translateY(-6px); }
  100% { transform: translateY(0); }
}

/* Chatbox */
.chatbox {
    position: fixed;
    bottom: 80px;
    right: 20px;
    width: 300px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    display: flex;
    flex-direction: column;
    overflow: hidden;
}

/* Header */
.header {
    background: #2563eb;
    color: white;
    padding: 10px;
    display: flex;
    justify-content: space-between;
}

/* Messages */
.messages {
    height: 250px;
    overflow-y: auto;
    padding: 10px;
}

.msg {
    margin-bottom: 8px;
    padding: 8px;
    border-radius: 8px;
    max-width: 80%;
}

.bot {
    background: #f3f4f6;
}

.user {
    background: #2563eb;
    color: white;
    margin-left: auto;
}

/* Input */
.input-box {
    display: flex;
    border-top: 1px solid #ddd;
}

input {
    flex: 1;
    padding: 8px;
    border: none;
    outline: none;
}

button {
    background: #2563eb;
    color: white;
    border: none;
    padding: 8px;
}
/* Typing bubble */
.typing {
  display: flex;
  gap: 4px;
  align-items: center;
}

/* Dots */
.typing span {
  width: 6px;
  height: 6px;
  background: #9ca3af;
  border-radius: 50%;
  animation: bounce 1.2s infinite;
}

.typing span:nth-child(2) {
  animation-delay: 0.2s;
}

.typing span:nth-child(3) {
  animation-delay: 0.4s;
}

/* Animation */
@keyframes bounce {
  0%, 80%, 100% {
    transform: scale(0);
  }
  40% {
    transform: scale(1);
  }
}
</style>