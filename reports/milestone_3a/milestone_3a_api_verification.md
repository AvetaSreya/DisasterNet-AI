# Milestone 3A — API & Server Verification

- **Backend Startup (`uvicorn app.main:app --host 127.0.0.1 --port 8000`):**
  - `GET http://127.0.0.1:8000/api/v1/health` -> **HTTP 200** (`{"status":"healthy","application":"DisasterNet AI","version":"1.0.0"}`)
  - `GET http://127.0.0.1:8000/docs` -> **HTTP 200** (Swagger UI loaded)
- **Frontend Startup (`npm.cmd run dev` on `http://127.0.0.1:5173`):**
  - `GET http://127.0.0.1:5173` -> **HTTP 200** (`556` bytes HTML shell)
- **Visual Browser Caveat:** Server HTTP responses and the Vite production bundle (`vite build`) were verified; no headless browser was launched to inspect live DOM rendering or browser console output.
