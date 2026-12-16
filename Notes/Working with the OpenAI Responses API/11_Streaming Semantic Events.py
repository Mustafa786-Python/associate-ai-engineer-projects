"""
You're building a weather assistant that provides real-time forecasts. The OpenAI client has been initialized and configured to work with the Responses API. You'll stream semantic events to track when the response starts, when text blocks finish, and when the full response is complete. This creates a more engaging user experience by showing progress as the model generates the forecast.
"""
prompt = "Explain how to read a weather forecast in one sentence for a beginner hiker."

with client.responses.create(model="gpt-5.4-mini", input=prompt, stream=True) as stream:
    for event in stream:
        # Find response created events
        if event.type == "response.created":
            print("Forecast generation started...\n")

        # Find output text completed events
        elif event.type == "response.output_text.done":
            print("\n--- Forecast complete ---\n")

        # Find response completed events
        elif event.type == "response.completed":
            print(f"\nFull forecast:\n{current_text}")