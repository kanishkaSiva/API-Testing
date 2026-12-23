import requests
url = "http://127.0.0.1:5001/api/beneficiaries"
headers = {
    "Authorization": "Bearer demo-token-123"
}
data={
    "account_number": 9087654,
    "name": "Rahul"
}
response=requests.patch(url,json=data,headers=headers)
print(response.status_code)
print(response.json())

