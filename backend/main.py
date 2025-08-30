from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3, requests, httpx, os
from fastapi.middleware.cors import CORSMiddleware
from vercel_utils import deploy_to_vercel

app = FastAPI()

# Add this CORS middleware setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- MODELS ----------
class RequestData(BaseModel):
    prompt: str
    provider: str
    api_key: str

# ---------- DATABASE ----------
def init_db():
    conn = sqlite3.connect("memory.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS history (prompt TEXT, reply TEXT)")
    conn.commit()
    conn.close()

init_db()

# ---------- AGENT RUN ----------
@app.post("/api/agent/run")
async def run_agent(data: RequestData):
    reply = ""

    # Choose provider
    if data.provider.lower() == "openai":
        reply = call_openai(data.prompt, data.api_key)
    elif data.provider.lower() == "openrouter":
        reply = call_openrouter(data.prompt, data.api_key)
    elif data.provider.lower() == "gemini":
        reply = call_gemini(data.prompt, data.api_key)
    else:
        reply = f"[Local AI] Response for: {data.prompt}"

    # Save memory
    conn = sqlite3.connect("memory.db")
    c = conn.cursor()
    c.execute("INSERT INTO history VALUES (?, ?)", (data.prompt, reply))
    conn.commit()
    conn.close()

    return {"reply": reply}

# ---------- AGENT HISTORY ----------
@app.get("/api/agent/history")
async def history():
    conn = sqlite3.connect("memory.db")
    c = conn.cursor()
    c.execute("SELECT * FROM history")
    rows = c.fetchall()
    conn.close()
    return {"history": rows}

# ---------- TOOLS ----------
def call_openai(prompt: str, api_key: str) -> str:
    try:
        headers = {"Authorization": f"Bearer {api_key}"}
        payload = {"model": "gpt-4o-mini", "messages": [{"role": "user", "content": prompt}]}
        r = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
        return r.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"[OpenAI Error] {str(e)}"

def call_openrouter(prompt: str, api_key: str) -> str:
    try:
        headers = {"Authorization": f"Bearer {api_key}"}
        payload = {"model": "deepseek/deepseek-r1:free", "messages": [{"role": "user", "content": prompt}]}
        r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=payload)
        data = r.json()
        print("OpenRouter response:", data)
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"[OpenRouter Error] {str(e)}"

def call_gemini(prompt: str, api_key: str) -> str:
    try:
        headers = {"Authorization": f"Bearer {api_key}"}
        r = httpx.post(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}",
                       json={"contents": [{"parts": [{"text": prompt}]}]})
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"[Gemini Error] {str(e)}"

# ---------- EXTRA TOOL: SIMPLE WEB SEARCH ----------
@app.get("/api/agent/search")
async def web_search(q: str):
    try:
        r = requests.get(f"https://duckduckgo.com/?q={q}&format=json")
        return r.json()
    except Exception as e:
        return {"error": str(e)}

# ---------- DEPLOYMENT PLACEHOLDER ----------
# ---------- DEPLOY TO VERCEL ----------
from fastapi import Body

@app.post("/api/agent/deploy")
async def deploy_app(
    project_name: str = Body(...),
    files: list = Body(...)
):
    # Replace with your actual Vercel credentials
    vercel_token = "mpfLc8wkDfTXb5i2sJNmvTfi"
    vercel_org_id = "aryans-projects-64a3420d"
    vercel_project_id = "YOUR_PROJECT_ID"

    url = deploy_to_vercel(
        project_name,
        files,
        vercel_token,
        vercel_org_id,
        vercel_project_id
    )
    if url:
        return {"deployment_url": url}
    else:
        return {"error": "Deployment failed"}
