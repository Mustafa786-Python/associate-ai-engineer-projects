from creatin import client


# usage funtion
def token_function(model, input, reason):
    response = client.responses.create(
        model=model,
        reasoning={"effort": reason},
        max_output_tokens=100,
        input=input,
    )

    return f"""
Input_tokens = {response.usage.input_tokens},
Output_tokens = {response.usage.output_tokens},
Text = {response.output_text}
"""


prompts = {
    "none": "Convert this to uppercase: hello world",
    "low": "Summarize this review in one sentence: 'The jacket fits well but the zipper broke after a week.'",
    "medium": "Compare Agile and Waterfall for building an online banking app, and recommend one with two reasons.",
    "high": "A shop sells 3 products with different profit margins and monthly stock limits. Plan how to split a 100,000 PKR budget to maximize profit, and show your steps.",
    "xhigh": "Design a database schema, an API, and a testing plan for a multi-tenant scheduling app that handles time zones, recurring events, and conflict detection. Point out the trade-offs and edge cases.",
}

model = "gpt-6-luna"
for effort, prompt in prompts.items():
    print(token_function(model, prompt, effort))
