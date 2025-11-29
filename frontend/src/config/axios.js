import axios from 'axios'

// Create axios instance with default config
const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000',
  timeout: 60000, // Increased timeout for Hugging Face API calls
  headers: {
    'Content-Type': 'application/json',
  },
})

export default api

