"""
You're building a financial analysis assistant that needs to provide users with current stock market information. Since LLMs have knowledge cutoffs, you need to enable web search to access real-time data. Additionally, for transparency and credibility, you want to show users which sources were consulted during the search.

The OpenAI client has been initialized as client, and you'll be querying for the current price of Netflix stock.
"""
# Create a response with web search enabled and sources included
response = client.responses.create(
    model="gpt-5.4-mini",
    tools=[{"type": "web_search"}],
    input="What is the current stock price of Netflix?",
    include=["web_search_call.action.sources"]
)

# Extract and print sources from web search calls
for item in response.output:
    if item.type == "web_search_call":
        print(item.action.sources)
        
print(response.output_text)