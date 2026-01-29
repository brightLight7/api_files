
import requests
import json

response = requests.get('https://jsonplaceholder.typicode.com/posts')

try:
    response.raise_for_status() # Raises an HTTPError for 4xx and 5xx status codes
    data = response.json() # Parse JSON if the response is successful
except requests.exceptions.HTTPError as err:
    print(f"HTTP error occurred: {err}")
except json.JSONDecodeError as err:
    print(f"JSON decoding error occurred: {err}")
print(data[:5])