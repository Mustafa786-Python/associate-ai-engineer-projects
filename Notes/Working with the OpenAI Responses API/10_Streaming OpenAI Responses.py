"""
You're building a cooking assistant app that generates recipes in real-time. The OpenAI client has been initialized and configured for you. You'll use the Responses API to stream recipe generation, displaying the text as it arrives to create a dynamic user experience.
"""
prompt = "List the core ingredients to make classic egg pasta pasta in a single line."

# Open a connection for a streaming request
with client.responses.create(model="gpt-5.4-mini", input=prompt, stream=True) as stream:
    current_text = ""

    # Complete the output text streaming
    for event in stream:
        if event.type == "response.output_text.delta":
            current_text += event
            print(current_text)