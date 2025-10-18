import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  base: './',   // 👈 关键行！让路径变成相对路径
  build: {
    outDir: 'dist'
  }
})
