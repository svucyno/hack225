/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#10b981', // green-500
          glow: '#34d399',
        },
        secondary: {
          DEFAULT: '#06b6d4', // cyan-500
          glow: '#22d3ee',
        },
        accent: {
          DEFAULT: '#8b5cf6', // violet-500
          glow: '#a78bfa',
        },
        dark: {
          bg: '#020617',
          card: 'rgba(15, 23, 42, 0.8)',
        }
      },
      animation: {
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'scan': 'scan 3s ease-in-out infinite',
      },
      keyframes: {
        scan: {
          '0%, 100%': { transform: 'translateY(0)', opacity: 0.5 },
          '50%': { transform: 'translateY(100%)', opacity: 1 },
        }
      }
    },
  },
  plugins: [],
}
