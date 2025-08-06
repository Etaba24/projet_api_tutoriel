import requests

endpoint = "http://localhost:8000/api/"

data = {
    'name':"avocat",
    'price': 1000,
    'description':"fruit"
}

response = requests.get(endpoint) #json=data c'etait la reponse

print(response.json()) 

print(response.status_code)