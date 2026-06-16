import requests
import random



headers = {"Content-Type": "application/json"}
url = "https://6a1bf7688858a003817b5dee.mockapi.io/orderdata/userCollection"


products = [
    {
        "id": random.randint(1,10),
        "product_name": "Dell Laptop",
        "product_price": 900
    },
    {
        "id": random.randint(1,10),
        "product_name": "Iphone Mobile",
        "product_price": 900
    }
]

payload = {
    "products": products,
    "message": "Order created successfully",
    "status": 200,
    "total_amount": sum(p.get("product_price") for p in products),
    "order_id": str(random.randint(1, 10))
  }

try:
        response = requests.post(url, json=payload, headers=headers)
        print(f"Order ID: {payload['order_id']}")
        print(f" -> Sent: Status={payload['status']}, Amount={payload['total_amount']}")
        print(f" -> Response Code: {response.status_code} | Response: {response.text}\n")

except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}\n")