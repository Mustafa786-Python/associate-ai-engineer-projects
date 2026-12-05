"""
You're building a scheduling assistant that helps coordinate meetings across different timezones. The OpenTimezone API provides timezone conversion services—you just need to send it a datetime, source timezone, and target timezone, and it returns the converted time. Your task is to create a function that makes this API call and returns a formatted result.

The requests and json modules have already been imported for you.
"""

def convert_timezone(date_time: str, from_timezone: str, to_timezone: str) -> str:
    """
    Convert a datetime from one timezone to another.
    
    Args:
        date_time: The datetime string in ISO format
        from_timezone: Source timezone
        to_timezone: Target timezone
    
    Returns:
        A string with the converted datetime and timezone information
    """
    # Set the API endpoint
    url = "https://api.opentimezone.com/convert"
    
    # Prepare the request payload
    payload = {"dateTime": "2024-05-20T14:30:00", "fromTimezone": "America/New_York" , "toTimezone": "Europe/London"}
    
    try:
        # Make the API request and extract converted time
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        data = response.json()
        converted_time = data.get('dateTime', 'N/A')
        
        return f"Time in {to_timezone}: {converted_time}"
    
    except requests.exceptions.RequestException as e:
        return f"Error converting timezone: {str(e)}"

# Test the function
result = convert_timezone('2025-01-20T14:30:00', 'America/New_York', 'Europe/London')
print(result)