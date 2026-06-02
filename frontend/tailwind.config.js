export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#172026",
        panel: "#f8faf9",
        line: "#d8e1df",
        teal: "#0f766e",
        tealDark: "#0b5f59",
        amber: "#b45309",
        rose: "#be123c",
      },
      boxShadow: {
        soft: "0 18px 55px rgba(23, 32, 38, 0.11)",
      },
    },
  },
  plugins: [],
};
