#post
import requests
url = "http://127.0.0.1:5001/api/beneficiaries"
headers = {
    "Authorization": "Bearer demo-token-123"
}
data={
    "account_number": 12345678,
    "name": "Rahul"
}
response=requests.post(url,json=data,headers=headers)
print(response.status_code)
print(response.json())