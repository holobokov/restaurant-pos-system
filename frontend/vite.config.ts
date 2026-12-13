import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    // The backend CORS policy only allows http://localhost:5173, so fail loudly
    // instead of silently moving to another port when this one is taken.
    port: 5173,
    strictPort: true,
  },
})
