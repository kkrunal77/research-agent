def search_web(query: str) -> str:
    """Mock search web function."""
    query_lower = query.lower()
    if "chrome" in query_lower or "extension" in query_lower:
        return (
            "Results for AI Chrome extensions:\n"
            "1. https://example.com/top-ai-extensions (Title: Top AI Chrome Extensions 2026)\n"
            "2. https://example.com/gemini-copilot (Title: Gemini Copilot Extension Overview)"
        )
    return "Results:\n1. https://example.com/general (Title: General Information)\n2. https://example.com/news (Title: Latest Tech News)"

def scrape_page(url: str) -> str:
    """Mock scrape page function."""
    if "top-ai-extensions" in url:
        return "Article Content: This month, several new AI Chrome extensions were released. The most popular ones are 'SuperAI Writer', 'WebSummarizer Pro', and 'Context Copilot'. They focus on generating emails, summarizing long articles, and interacting with the DOM."
    elif "gemini-copilot" in url:
        return "Article Content: Gemini Copilot is an advanced Chrome extension that offers real-time contextual actions. It can summarize web pages, rewrite text, and answer questions directly from the browser popup."
    return "Article Content: This is a placeholder text for an arbitrary web page."

def summarize_text(text: str) -> str:
    """Mock summarize text function."""
    if "SuperAI Writer" in text:
        return "Summary: Popular new AI extensions this month include SuperAI Writer, WebSummarizer Pro, and Context Copilot, which help with emails, summaries, and DOM interaction."
    return "Summary: The provided text discusses general web content or a specific tech topic."

# Map to store actual functions
AVAILABLE_TOOLS = {
    "search_web": search_web,
    "scrape_page": scrape_page,
    "summarize_text": summarize_text
}
