from creatin import client

response = client.responses.create(
    model="gpt-6-luna",
    instructions="Explain in Consize manner",
    reasoning={"effort": "low"},
    input="A snail is at the bottom of a 10-meter well. Each day it climbs up 3 meters, and each night it slips back 2 meters. How many days will it take the snail to reach the top of the well?",
    max_output_tokens=100,
)
print("\n\n")
print(f"Input_Tokens: {response.usage.input_tokens}\nOutput_Tokens: {response.usage.output_tokens}")  # type: ignore

# Loop through each item in the response output
for item in response.output:
    # Check if the item is a reasoning item
    if item.type == "reasoning":
        if item.summary:
            print(f"Reasoning: {item.summary[0]}")
        else:
            print("No reasoning summary found.")

    # Check if the item is a message item
    if item.type == "message":
        print(f"Assistant: {item.content[0].text}") #type: ignore
