import requests
import json
response = requests.get('https://jsonplaceholder.typicode.com/todos')
if response.status_code == 200:
    # Parse the JSON response content
    data = json.loads(response.text)
    # Now 'data' contains the structured JSON data
    print(data[:3])