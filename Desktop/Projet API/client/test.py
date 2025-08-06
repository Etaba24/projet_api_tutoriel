import requests

endpoint = "http://localhost:8000/api/?q=berci"

response = requests.get(endpoint)

print(response.json()) 

print(response.status_code)