import requests
# Example: Making a GET request to a real API service
response = requests.get('https://jsonplaceholder.typicode.com/posts')
# Check if the request was successful (status code 200)
if response.status_code == 200:
    # Extract and print the response content (data)
    print(response.text)