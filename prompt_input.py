import requests

API_URL = 'http://127.0.0.1:5000/inference'

input_prompt = input("Input text : ")

response = requests.post(
    API_URL,
    json={'text' : input_prompt}
)

if response.ok:
    print(response.json()['result'])
else:
    print('Error', response.text)

