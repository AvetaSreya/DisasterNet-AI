# Milestone 3A — Frontend Setup

- **Framework:** React `^18.3.1` + Vite `^6.0.11` (`@vitejs/plugin-react@^4.3.4`), `116` npm packages installed (`0` vulnerabilities).
- **Modular Structure:**
  - `src/services/api.js`: Reusable `fetchHealthStatus()` client reading `VITE_API_BASE_URL` (default `http://127.0.0.1:8000`).
  - `src/hooks/useBackendHealth.js`: Manages `loading` / `connected` / `disconnected` backend health state.
  - `src/components/Header.jsx`, `ModuleCard.jsx`, `Footer.jsx` and `src/layouts/MainLayout.jsx`.
  - `src/pages/DashboardPage.jsx`: Displays DisasterNet AI overview, live backend health status box, and 6 `Under Development` module placeholder cards (zero fabricated flood/resource data).
- **Production Build Verification:** `npm.cmd run build` succeeded (`35 modules transformed`, `dist/` built in `1.51s`).
