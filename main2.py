import requests

year = input("enter a year:")
res = requests.get(url=f"https://getfullyear.com/api/year")

if res.status_code == 200:
  data = res.json()
  features = data['features']
  for entry in features:
    print(entry['sponsored'])