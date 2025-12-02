import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  build: {
    rollupOptions: {
      output: {
        manualChunks: {
          'react-vendor': ['react', 'react-dom'],
          'syntax-highlighter': ['react-syntax-highlighter'],
        }
      }
    },
    chunkSizeWarningLimit: 1500 // Suppress warning temporarily
  }
})
