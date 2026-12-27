import time
from creatin import client

start_time = time.time()

# Writing Prompt
prompt = "How many of the letter 's' are in the sentence, 'Mississippi are possessive over their successes?'"

# creating reponse
response = client.responses.create(
    model="gpt-6-luna", input=prompt, max_output_tokens=100
)

run_time = time.time() - start_time
print("\n\n")
print(response.output_text)

# print(f"Run Time: {run_time:.2f}s")
