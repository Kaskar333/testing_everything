import requests


url = "https://6a1bf7688858a003817b5dee.mockapi.io/orderdata/userCollection"
response = requests.get(url)

statuscode = response.status_code
responseData = response.json()

for data in responseData:
    if data.get("status") == 200:
        print(f"Order Id {data.get("order_id")} has status 200")

    if data.get("total_amount") <= 0:
        print(f"Order Id {data.get("order_id")} has total amount less than or equal to 0")


