import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { fileURLToPath, URL } from "node:url";

export default defineConfig({
  plugins: [react()],

  resolve: {
    alias: {
      "@": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },

  server: {
    host: "0.0.0.0",
    port: 8082,

    // Allow your staging domain.
    allowedHosts: ["onehealth-stage.indevconsultancy.in"],

    proxy: {
      "/api": {
        target: "http://127.0.0.1:8000",
        changeOrigin: true,
      },
    },
  },

  preview: {
    host: "0.0.0.0",
    port: 8082,
    allowedHosts: ["onehealth-stage.indevconsultancy.in"],
  },

  build: {
    target: "es2020",
    minify: "esbuild",
    cssCodeSplit: true,
    rollupOptions: {
      output: {
        manualChunks(id) {
          const moduleId = id.replace(/\\/g, "/");
          if (/\/node_modules\/(echarts|zrender)\//.test(moduleId)) return "vendor-charts";
          if (/\/node_modules\/(react|react-dom|react-router|react-router-dom|scheduler)\//.test(moduleId)) return "vendor-react";
          if (/\/node_modules\/(@reduxjs\/toolkit|react-redux|redux|redux-thunk|immer|reselect)\//.test(moduleId)) return "vendor-state";
        },
      },
    },
    chunkSizeWarningLimit: 600,
  },
});
