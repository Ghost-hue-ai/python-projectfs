import requests


url = "https://hexarate.paikama.co/api/rates/USD/GBP/latest"

def get_request(url):
  data = requests.get(url).json()
  return data


print(get_request(url))

