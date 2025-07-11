// frontend/tailwind.config.cjs
module.exports = {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        primary: "#007BB8",
        lightgray: "#f3f3f3"
      },
      fontFamily: {
        geek: ['"Fira Code"', 'monospace']
      }
    }
  },
  darkMode: "class",
  plugins: []
};
