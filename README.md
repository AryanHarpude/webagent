
# AI Agent Project (Final)

## How to Run on Windows 11 (VS Code)

1. **Install Python 3.10+** and **Node.js 18+**
2. Open project in **VS Code**
3. Open terminal and set up backend:
   ```sh
   cd backend
   pip install fastapi uvicorn pydantic sqlite3
   ```
   Run:
   ```sh
   uvicorn main:app --reload
   ```
   Backend runs on `http://127.0.0.1:8000`

4. Open new terminal for frontend:
   ```sh
   cd frontend
   npm install
   npm run dev
   ```
   Frontend runs on `http://127.0.0.1:5173`

5. Or simply double-click `run_all.bat` to start both.

6. Open the frontend in browser, paste your API key, select provider, enter a prompt → get AI response.

Enjoy 🚀
