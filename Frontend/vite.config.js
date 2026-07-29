import { fileURLToPath, URL } from "node:url";
import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ mode }) => {
  const envDir = fileURLToPath(new URL(".", import.meta.url));
  const env = loadEnv(mode, envDir, "");

  return {
    plugins: [react()],
    server: {
      host: env.HOST || "0.0.0.0",
      port: Number(env.PORT || 3000),
    },
  };
});
