import requests
url="http://127.0.0.1:5001/api/beneficiaries/1"
response=requests.delete(url)
print(response.status_code)