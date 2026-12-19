import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { cpSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

// Serve the existing DummyModule folder in dev and copy it unchanged into the build.
function dummyModulePortal() {
  const sourceDir = fileURLToPath(new URL("./src/features/DummyModule", import.meta.url));

  return {
    name: "dummy-module-portal",
    configureServer(server) {
      server.middlewares.use((req, _res, next) => {
        if (req.url?.startsWith("/DummyModule/")) {
          req.url = req.url.replace("/DummyModule/", "/src/features/DummyModule/");
        }
        next();
      });
    },
    writeBundle(outputOptions) {
      cpSync(sourceDir, resolve(outputOptions.dir, "DummyModule"), { recursive: true });
    },
  };
}

export default defineConfig({
  plugins: [react(), dummyModulePortal()],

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
