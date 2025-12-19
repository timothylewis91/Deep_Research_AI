"""
search_agent.py

Agent that performs a web search and returns a concise summary.

NOTES:
- WebSearchTool forces tool usage (tool_choice='required') so it actually searches.
- Keep summary short because it feeds into the writer agent.
- You can upgrade later by returning structured output (URLs, titles, etc.)
"""

from agents import Agent, WebSearchTool, ModelSettings

INSTRUCTIONS = (
    "You are a research assistant. Given a search term, you search the web for that term and "
    "produce a concise summary of the results. The summary must be 2-3 paragraphs and less than 300 "
    "words. Capture the main points. Write succinctly; incomplete sentences are fine. "
    "This will be consumed by someone synthesizing a report, so capture the essence and ignore fluff. "
    "Do not include any commentary besides the summary."
)

search_agent = Agent(
    name="SearchAgent",
    instructions=INSTRUCTIONS,
    tools=[WebSearchTool(search_context_size="low")],
    model="gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required"),
)
