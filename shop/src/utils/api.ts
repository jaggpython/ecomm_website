import { API } from "../config"

const getToken = () => localStorage.getItem("token")

// 🔥 GET request
export const apiGet = async (url: string) => {
  const res = await fetch(url, {
    headers: {
      "Authorization": `Bearer ${getToken()}`
    }
  })
  return res.json()
}

// 🔥 POST request
export const apiPost = async (url: string, data: any) => {
  const res = await fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${getToken()}`
    },
    body: JSON.stringify(data)
  })
  return res.json()
}

// 🔥 Upload (FormData)
export const apiUpload = async (url: string, formData: FormData) => {
  const res = await fetch(url, {
    method: "POST",
    headers: {
      "Authorization": `Bearer ${getToken()}`
    },
    body: formData
  })
  return res.json()
}