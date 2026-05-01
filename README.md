# Agentic AI Research Assistant (Mini Perplexity)

This project is a functional end-to-end Agentic AI Research Assistant designed to solve complex queries through an iterative reasoning loop. It follows a strict "Thought → Action → Observation" pattern, maintaining full conversation history and displaying its internal reasoning process to the user.

---

## 🚀 Compliance with Requirements

This application is built to follow the specific architectural steps required for the Agentic Research Assistant assignment:

### 1. Iterative LLM Loop with "ALL" Past Interaction
The agent does not just call the LLM once. It follows the chain:
`Query1 → LLM Response → Tool Call: Tool Result → Query2 → LLM Response → Tool Result → Result`

**How it works precisely:**
- **State Management**: Inside `agent.py`, we maintain a `history` list.
- **Persistence**: Every "Thought" the LLM has, every "Tool Call" it initiates, and every "Tool Result" returned by the system is appended to this list.
- **Context Injection**: For each new step (Query2, Query3, etc.), the **entire history** is sent back to the LLM. This ensures the agent remembers what it has already searched for and what it learned in previous steps, preventing loops and hallucinations.

### 2. Transparent Reasoning Chain (UI Logs)
Unlike standard chatbots that only show a final answer, this extension displays the **Agent's Reasoning Chain**.

**How it works precisely:**
- **Internal Logging**: The backend returns a `logs` array containing every intermediate step.
- **Sequential Rendering**: The frontend (`app.js`) uses a sequential rendering engine to display:
    - 🧠 **Thoughts**: The raw reasoning of the agent.
    - 🔧 **Tool Calls**: The specific tool name and arguments being used.
    - 📊 **Tool Results**: The raw data retrieved from the tool.
- **User Experience**: This provides "White Box" transparency, so the user can verify the research steps taken by the AI.

### 3. Custom Tool Functions
The agent is equipped with **3 custom tools** specifically tailored for research:
1.  **`search_web(query)`**: High-level discovery to find relevant URLs.
2.  **`scrape_page(url)`**: Deep-dive extraction to pull raw text content from specific pages.
3.  **`summarize_text(text)`**: Information distillation to compress long articles into actionable insights.

### 4. Simple & Clean Design
The project prioritizes simplicity and readability:
- **Backend**: Python (FastAPI) for lightweight and fast API handling.
- **Frontend**: Vanilla JS/CSS for a premium, fast-loading "Glassmorphism" UI.
- **Integration**: Designed to be run locally as a server and easily ported to a Chrome Extension popup.

---

## 🛠️ Technical Setup

### Prerequisites
- Python 3.8+
- Gemini API Key (stored in `.env`)

### Installation
1. Install dependencies:
   ```bash
   pip install fastapi uvicorn requests python-dotenv
   ```
2. Start the server:
   ```bash
   python3 main.py
   ```
3. Open `http://localhost:8000` in your browser.

---

## 📽️ Submission Details
- **Logic**: Follows the multi-turn agentic loop.
- **Logs**: Backend logs all LLM interactions for transparency.
- **Tools**: 3+ custom-built tools for the research use case.
