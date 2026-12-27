from creatin import client
import time


system_prompt = "You are a helpful Teacher who provides concise, personalized explanations."
latest_response_id = None

while True:
    
    #Asking from users
    query = input("Ask: ").strip()
    if query.lower() == "exit":
        break
    if not query:
        continue
    start_time = time.time()
    response = client.responses.create(
        model= "gpt-6-luna",
        instructions=system_prompt,
        input = query,
        previous_response_id=latest_response_id,
        max_output_tokens= 100, 
        reasoning= {"effort": "none"}
        )

    run_time = time.time() - start_time

    print(f"""
    Input_tokens = {response.usage.input_tokens}
    Output_tokens = {response.usage.output_tokens}
    Run_Time = {run_time:.2f}s

    Answer: {response.output_text}
-----------------------------------------------------------------------------------
""")
    latest_response_id = response.id
    