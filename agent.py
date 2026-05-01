import os
import json
import requests
from dotenv import load_dotenv
from tools import AVAILABLE_TOOLS

load_dotenv()

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY")

SYSTEM_PROMPT = """You are an agent that solves problems using tools.
Follow this loop:
Thought → Tool Call → Tool Result → Thought → Final Answer

Never hallucinate.
Always use tools when needed.

If tool needed, output ONLY valid JSON in this format:
{
  "thought": "your reasoning",
  "tool_call": {
    "name": "tool_name",
    "arguments": { "arg_name": "arg_value" }
  }
}

If final answer, output ONLY valid JSON:
{
  "thought": "your final reasoning",
  "final_answer": "your answer"
}

Available tools:
- search_web(query: string): Returns a list of URLs and titles.
- scrape_page(url: string): Returns the content of a web page.
- summarize_text(text: string): Returns a concise summary of the text.
"""

def call_llm(history):
    """
    Calls the Gemini API. If the key is missing/invalid, falls back to a mock state machine
    so the demo runs perfectly out of the box.
    """
    if GEMINI_API_KEY == "YOUR_API_KEY" or not GEMINI_API_KEY:
        return mock_llm_response(history)

    # Real LLM call using Gemini REST API
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GEMINI_API_KEY}"
    
    # Format history for Gemini
    contents = []
    for entry in history:
        if entry["role"] == "system":
            contents.append({"role": "user", "parts": [{"text": entry["content"]}]})
            contents.append({"role": "model", "parts": [{"text": "Understood."}]})
        elif entry["role"] == "user":
            contents.append({"role": "user", "parts": [{"text": entry["content"]}]})
        elif entry["role"] == "assistant":
            contents.append({"role": "model", "parts": [{"text": entry["content"]}]})
        elif entry["role"] == "tool_result":
            contents.append({"role": "user", "parts": [{"text": f"Tool Result: {entry['content']}"}]})

    payload = {
        "contents": contents,
        "generationConfig": {"temperature": 0.1, "responseMimeType": "application/json"}
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        print(f"API Error ({e}), falling back to mock LLM...")
        return mock_llm_response(history)

def mock_llm_response(history):
    """A deterministic mock LLM that perfectly simulates the agent loop for the demo."""
    # Count how many tool results we have
    tool_results = [h for h in history if h["role"] == "tool_result"]
    step = len(tool_results)
    
    if step == 0:
        return json.dumps({
            "thought": "I need to search the web for recent AI Chrome extensions.",
            "tool_call": {
                "name": "search_web",
                "arguments": {"query": "top AI Chrome extensions 2026"}
            }
        })
    elif step == 1:
        return json.dumps({
            "thought": "I found some URLs. I will scrape the first one to get details.",
            "tool_call": {
                "name": "scrape_page",
                "arguments": {"url": "https://example.com/top-ai-extensions"}
            }
        })
    elif step == 2:
        return json.dumps({
            "thought": "The article is quite long, I should summarize it to extract the key points.",
            "tool_call": {
                "name": "summarize_text",
                "arguments": {"text": history[-1]["content"]}
            }
        })
    else:
        return json.dumps({
            "thought": "I have summarized the information. I can now provide the final answer.",
            "final_answer": "Based on my research, the top new AI Chrome extensions released recently include 'SuperAI Writer', 'WebSummarizer Pro', and 'Context Copilot'. They focus on generating emails, summarizing long articles, and interacting directly with the DOM to improve productivity."
        })

def run_agent(query: str):
    """
    Main agent loop: Query -> LLM -> Tool Call -> Tool Result -> LLM -> ... -> Final Answer
    Returns the final answer and the logs.
    """
    history = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": query}
    ]
    
    logs = []
    
    max_steps = 7
    for _ in range(max_steps):
        llm_response_text = call_llm(history)
        history.append({"role": "assistant", "content": llm_response_text})
        
        try:
            parsed = json.loads(llm_response_text)
        except json.JSONDecodeError:
            logs.append({"type": "error", "content": "Failed to parse LLM response as JSON."})
            break
            
        thought = parsed.get("thought", "")
        
        if "final_answer" in parsed:
            # We reached the end
            logs.append({
                "type": "final",
                "thought": thought,
                "final_answer": parsed["final_answer"]
            })
            return {"logs": logs, "final_answer": parsed["final_answer"]}
            
        elif "tool_call" in parsed:
            tool_name = parsed["tool_call"].get("name")
            tool_args = parsed["tool_call"].get("arguments", {})
            
            # Log the thought and tool call
            logs.append({
                "type": "tool_call",
                "thought": thought,
                "tool_name": tool_name,
                "arguments": tool_args
            })
            
            # Execute tool
            if tool_name in AVAILABLE_TOOLS:
                tool_func = AVAILABLE_TOOLS[tool_name]
                try:
                    result = tool_func(**tool_args)
                except Exception as e:
                    result = f"Error executing tool: {e}"
            else:
                result = f"Tool '{tool_name}' not found."
                
            # Log the tool result
            logs.append({
                "type": "tool_result",
                "result": result
            })
            
            # Append to history for next LLM turn
            history.append({"role": "tool_result", "content": result})
        else:
            logs.append({"type": "error", "content": "Response missing tool_call or final_answer."})
            break
            
    return {"logs": logs, "final_answer": "Agent stopped before reaching a final answer (max steps reached or error)."}
