/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        rose: {
          DEFAULT: '#b85c78',
          dark: '#a04d68',
          deep: '#8a3f57',
          tint: '#f9eef2',
        },
        peach: '#fce9de',
        ink: {
          DEFAULT: '#1f2a44',
          900: '#0f172a',
          700: '#334155',
          600: '#475569',
          500: '#64748b',
          400: '#94a3b8',
        },
        line: {
          DEFAULT: '#e2dad5',
          2: '#efe9e5',
        },
        page: '#f7f3f0',
        human: '#a04d68',
        animal: '#c2410c',
        env: '#15803d',
        coord: '#475569',
        brand: {
          navy: '#1f2a44',
          rose: '#b85c78',
          teal: '#0f766e',
          'teal-dark': '#0b5951',
          amber: '#b45309',
          plum: '#7c3aed',
        },
      },
      animation: {
        fadeIn: 'fadeIn 0.25s ease-out',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0', transform: 'translateY(4px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
      },
    },
  },
  plugins: [],
};
