import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}"
  ],
  theme: {
    extend: {
      colors: {
        ink: "#17202a",
        panel: "#ffffff",
        line: "#d8dee6",
        mist: "#f4f7fa",
        riskRed: "#c2413b",
        riskOrange: "#d97706",
        riskGreen: "#168a55",
        riskBlue: "#2563eb"
      },
      boxShadow: {
        subtle: "0 12px 28px rgba(23, 32, 42, 0.08)"
      }
    }
  },
  plugins: []
};

export default config;
