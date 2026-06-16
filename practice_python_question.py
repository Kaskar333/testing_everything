import re
# users = [
#     {"email": "john@test.com"},
#     {"email": "sarah@test.com"},
#     {"email": "john@test.com"},
#     {"email": ""},
#     {"email": None}
# ]
# Can you write a script that prints:

# Duplicate emails
# Invalid emails
# Total valid users
regex_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
# validEmails = []
# seen = set()
# duplicates = set()

# for i, user in enumerate(users):
#     email = user.get("email")
#     if email:
#         if email in seen:
#             duplicates.add(email)
#         else:
#             seen.add(email)

#     if email and re.fullmatch(regex_pattern, email):
#         validEmails.append(email)
#         print(f"{email} is valid email")

#     if email is None or email == "":
#         print(f"Index {i} {email} is invalid email")
        
# print(f"Total valid emails: {len(validEmails)}")
# print("Duplicate emails:", list(duplicates))

# seen = set()
# duplicates = set()

# for user in users:
#     email = user.get("email")
#     if email:
#         if email in seen:
#             duplicates.add(email)
#         else:
#             seen.add(email)

# Record 2: Name is empty
# Record 3: ID is missing
# Record 4: Email is empty

# users = [
#     {"id": 1, "name": "John", "email": "john@test.com"},
#     {"id": 2, "name": "", "email": "sarah@test.com"},
#     {"id": None, "name": "Mike", "email": "mike@test.com"},
#     {"id": 4, "name": "Anna", "email": ""}
# ]

# for i, user in enumerate(users, start=1):
#     email = user.get("email")
#     name = user.get("name")
#     id = user.get("id")

#     if name.strip() == "":
#         print(f"Record {i} Name is empty")
#     if id is None or type(id) != int:
#         print(f"Record {i} ID is missing or not an integer")
#     if email.strip().lower() == "":
#         print(f"Record {i} Email is empty")

# Write validation logic to verify:

# Status is 200
# Message is "Success"
# Every order has a valid order_id
        
# response = {
#     "status": 200,
#     "message": "Success",
#     "data": [
#         {"order_id": 1001},
#         {"order_id": 1002},
#         {"order_id": None}
#     ]
# }


# if response.get("status") == 200 or response.get("status") == type(int) and response.get("message") == "Success":
#     print("Status is 200 Message is Success.")

# for order in response.get("data"):
#     for orderid in order:
#         if not order.get(orderid) is None:
#             print(f"Valid order_id: {order.get(orderid)}")
    # print(order)
    # for id in order:
    # if not response.get("data")[0].get("order_id") is None:
    #     print(f"Every order has a valid order_id: {response.get('data')[0].get('order_id')}")


# transactions = [
#     "TXN001",
#     "TXN002",
#     "TXN003",
#     "TXN001",
#     "TXN004",
#     "TXN002",
# ]

# seenIds = set()
# duplicateIds = set()


# for transaction in transactions:
#     if transaction.strip().upper() in seenIds:
#         duplicateIds.add(transaction)
#     else:
#         seenIds.add(transaction)

# print(f"Duplicate transactions: {list(duplicateIds)}")

# ["pdf", "jpg", "png", "docx"]

# files = [
#     "invoice.pdf",
#     "image.jpg",
#     "script.exe",
#     "report.docx",
#     "virus.bat"
# ]
# for file in files:
#     if file.split(".")[-1] in ["exe", "bat"]:
#         print(f"{file}")
    # if file.endswith(".exe") or file.endswith(".bat"):
    #     print(f"{file} is malicious")

# Using Python, validate:

# success is true
# every user has non-empty email

# response = {
#   "success": True,
#   "users": [
#     {
#       "id": 1,
#       "email": "john@test.com"
#     },
#     {
#       "id": 2,
#       "email": ""
#     }
#   ]
# }

# if response.get("success") == True:
#     print("Success is True")

# for user in response.get("users"):
#     if user.get("email").strip().lower() == "":
#         print(f"User has no email: {user}")

# from selenium import webdriver
# from selenium.webdriver.common.by import By
# driver = webdriver.Chrome()
# driver.maximize_window()
# driver.get("https://example.com")

# element = driver.find_element(By.ID, "login-btn")
# element.is_displayed().is_enabled()
# element.click()

# element.click()

# from playwright.sync_api import sync_playwright

# def run(playwright: sync_playwright) -> None:
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#     page.goto("https://example.com")

#     page.locator("#login-btn").click()
#     browser.close()

# with sync_playwright() as playwright:
#     run(playwright)


# Ques 1:
# Print users where status == success BUT code != 200
# response = [
#     {"userId": 1, "status": "success", "code": 200},
#     {"userId": 2, "status": "failed", "code": 500},
#     {"userId": 3, "status": "success", "code": 200},
#     {"userId": 4, "status": "success", "code": 500}
# ]

# for user in response:
#   userId =user.get("userId")
#   status = user.get("status")
#   code = user.get("code")
#   if status == "success" and code != 200:
#     print(f"User {userId} has status {status} and code {code}")

# Ques 2:
# Duplicate emails
# Invalid emails
# Total valid emails

emails = [
    "a@test.com",
    "b@test.com",
    "a@test.com",
    "",
    None,
    "c@test.com",
    "b@test.com"
]

seen = set()
duplicates = set()


for userEmail in emails:
  if userEmail in seen:
      duplicates.add(userEmail)
  else:
      seen.add(userEmail)
print(f"Duplicate emails: {list(duplicates)}")


validEmails = set()
for idx, dupuserEmail in enumerate(emails):
  if dupuserEmail is None or dupuserEmail == "":
        print(f"Email at index {idx} is invalid")

  if dupuserEmail and re.fullmatch(regex_pattern, dupuserEmail):
    validEmails.add(dupuserEmail)
  
print(f"Valid emails: {list(validEmails)}")


  

    


# Ques 4:
# No first is not valid the most important thing is that orderId is null which should not be null cause if someone on prod see it means system has no integrity.
# first i would check that is it cause of some test case we missed or is it happening on every order, we to check does the api respond the correct payload or not, 
# then need to check DB that if there is an order created or not if yes then where is "orderId"? check networking or race codntions.



#Ques 5:
# {
#   "status": 200,
#   "message": "Order created",
#   "orderId": None
# }

# transactions = [
#     {"id": 1, "amount": 100},
#     {"id": 2, "amount": -50},
#     {"id": 3, "amount": 0},
#     {"id": 4, "amount": 200}
# ]
# totalAmount = 0
# for item in transactions:
#   if item.get("amount") <= 0:
#     print(f"Invalid transaction amount in ID: {item.get("id")}")

#   if item.get("amount") > 0:
#     totalAmount += item.get("amount")
# print(f"TotalAmount: {totalAmount}")


