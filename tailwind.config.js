/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        poppins: ['Poppins', 'sans-serif'],
        anton: ['"Anton SC"', 'Anton', 'sans-serif'],
        mono: ['"Chivo Mono"', 'monospace'],
      },
      colors: {
        brand: {
          dark: '#080808',
          card: '#121212',
          cardBorder: '#262626',
          muted: '#9a9a9a',
          red: '#ff0000',
        }
      }
    },
  },
  plugins: [],
}
