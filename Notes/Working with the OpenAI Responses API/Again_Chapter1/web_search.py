from creatin import client
import time

starttime = time.time()
response = client.responses.create(
    model="gpt-6-luna",
    reasoning={"effort": "low"},
    input="What is the latest Python version released",
    max_output_tokens=100,
    tools=[{"type": "web_search"}],
    include=["web_search_call.action.sources"],
)

run_time = time.time() - starttime
print(f"{run_time:.2f}s")
for item in response.output:
    if item.type == "web_search_call":
        print(item.action.sources)
