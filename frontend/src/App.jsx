
import React from "react";
import { useState } from "react";
import API_URL from "./config";

function App() {
  const [apiKey, setApiKey] = useState("");
  const [provider, setProvider] = useState("");
  const [prompt, setPrompt] = useState("");
  const [reply, setReply] = useState("");

  const runAgent = async () => {
    try {
      const response = await fetch(`${API_URL}/api/agent/run`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          api_key: apiKey,
          provider: provider,
          prompt: prompt,
        }),
      });
      const data = await response.json();
      setReply(data.reply);
    } catch (err) {
      console.error("Error running agent:", err);
      setReply("⚠️ Failed to connect to backend.");
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-900">
      <div className="bg-gray-800 p-8 rounded-2xl shadow-xl w-96">
        <h1 className="text-white text-2xl font-bold mb-6 text-center">
          🤖 AI Agent
        </h1>

        <input
          type="text"
          placeholder="Your API Key"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          className="w-full mb-4 p-2 rounded bg-gray-700 text-white"
        />

        <select
          value={provider}
          onChange={(e) => setProvider(e.target.value)}
          className="w-full mb-4 p-2 rounded bg-gray-700 text-white"
        >
          <option value="">Select Provider</option>
          <option value="openai">OpenAI</option>
          <option value="openrouter">OpenRouter</option>
        </select>

        <input
          type="text"
          placeholder="Enter a task or goal"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          className="w-full mb-4 p-2 rounded bg-gray-700 text-white"
        />

        <button
          onClick={runAgent}
          className="w-full bg-blue-500 hover:bg-blue-600 text-white p-2 rounded font-semibold"
        >
          🚀 Run Autonomous
        </button>

        {reply && (
          <div className="mt-6 p-3 bg-gray-700 rounded text-white">
            <strong>Agent Reply:</strong>
            <p>{reply}</p>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
