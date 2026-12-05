tools = [
    {
        # Define a function tool called convert_timezone
        "type": "function",
        "name": "female_to_male_conversion",
        "description": "You only take females genders. Convert female genders into male genders": {
            "type": "object",
            # Define the parameter names, types, and descriptions
            "properties": {
                "female_gender": {
                    "type": "string",
                    "description": "Female gender is given"
                }
            },
            # Ensure that all three parameters are required
            "required": ["female_gender"],
            "additionalProperties": False
        }
    }
]

messages = [{"role": "user", "content": "Cat male gender"}]
response = client.responses.create(model="gpt-5.4-mini", input=messages, tools=tools)
messages += response.output

# Process function calls and execute the timezone conversion
for item in response.output:
    if item.type == "function_call":
        if item.name == "female_to_male_conversion":
            timezone_result = female_to_male_conversion(**json.loads(item.arguments))
            
            # Append function output to messages
            messages.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps({"female_to_male_conversion": timezone_result})})
# Make second API request with function results
response = client.responses.create(model="gpt-5.4-mini", input=messages, tools=tools)
print(response.output_text)