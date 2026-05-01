# Walkthrough: Agentic AI Research Assistant

This document demonstrates how the Agentic AI Research Assistant (Mini Perplexity) operates, fulfills the "multiple reasoning steps" requirement, and manages its internal state.

---

## 1. The Reasoning Loop in Action

When you submit a query like *"What are the top AI Chrome extensions in 2026?"*, the following sequence occurs:

### Step 1: Initial Thought & Search
The Agent receives the query and realizes it lacks data.
- **Thought**: *"I need to search the web for recent AI Chrome extensions."*
- **Action**: Calls `search_web(query="top AI Chrome extensions 2026")`.
- **Result**: Receives a list of URLs and titles.

### Step 2: Analysis & Selection
The Agent looks at the search results and decides which one to explore.
- **Thought**: *"I found some URLs. I will scrape the first one to get details."*
- **Action**: Calls `scrape_page(url="...")`.
- **Result**: Receives the raw text content of the article.

### Step 3: Synthesis & Summarization
The Agent processes the raw text to extract only the most relevant facts.
- **Thought**: *"The article is quite long, I should summarize it to extract the key points."*
- **Action**: Calls `summarize_text(text="...")`.
- **Result**: Receives a concise summary of the top extensions.

### Step 4: Final Answer
The Agent combines all previous tool results into a structured final response.
- **Thought**: *"I have summarized the information. I can now provide the final answer."*
- **Final Answer**: *"Based on my research, the top extensions include..."*

---

## 2. Technical Implementation: History Tracking

The core requirement of **storing ALL past interaction** is handled in `agent.py`. 

### The History Object
Every step of the way, the system maintains a `history` list that looks like this:
```json
[
  {"role": "system", "content": "You are a research agent..."},
  {"role": "user", "content": "What are top AI extensions?"},
  {"role": "assistant", "content": "{\"thought\": \"I need to search...\", \"tool_call\": {...}}"},
  {"role": "tool_result", "content": "Search results: 1. example.com ..."}
]
```
For **Query2** and **Query3**, this entire object is sent to the LLM, ensuring it has "perfect memory" of the conversation.

---

## 3. Interpreting the UI Logs

The frontend displays these logs in real-time to provide transparency. This is what you should show in your video:

1.  **🧠 Thought**: Highlights the "Brain" of the AI.
2.  **🔧 Tool Call**: Shows the exact function and parameters used.
3.  **📊 Tool Result**: Displays the raw data found by the agent.
4.  **🏆 Final Answer**: The ultimate conclusion.

---

## 4. How to Run for Demo
1.  Ensure your API Key is in `.env`.
2.  Run `python3 main.py`.
3.  Navigate to `http://localhost:8000`.
4.  Enter your query and record the "Agent Logs" as they appear!
