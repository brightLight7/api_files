import requests
import json
try:
    response = requests.get('https://jsonplaceholder.typicode.com/photos')
    response.raise_for_status() # Raises an HTTPError for 4xx and 5xx status codes
    data = response.json() # Parse JSON if the response is successful
    thumbnail_url = data[3]["thumbnailUrl"] # Retrieve the thumbnailUrl of the 4th photo
    print(thumbnail_url)
# In case the HTTP request fails
except requests.exceptions.HTTPError as err:
    print(f"HTTP error occurred: {err}")
# In case the JSON decoding fails
except json.JSONDecodeError as err:
    print(f"JSON decoding error occurred: {err}")
# In case the "thumbnailUrl" key or the data structure is missing
except KeyError as err:
    print(f"KeyError occurred: {err}")
# In case there are not enough items in the data list
except IndexError as err:
    print(f"IndexError occurred: {err}")
# An 'except' Exception block is added to catch unexpected errors that might occur during
# code execution. It's a catch-all for unhandled errors, useful for debugging but
# not recommended in production code.
except Exception as err:
    print(f"An unexpected error occurred: {err}")