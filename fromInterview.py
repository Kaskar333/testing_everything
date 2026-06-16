# response = [
#     {"guestId" : 12, "status" : "arrived"}, 
#     {"guestId" : 12, "status": "departed"},
#     {"guestId" : 13, "status " : "departed"}, 
#     {"status": "arrived"}, 
#     {"guestId": 0, "status": "arrived"},
# ]

response = [
{"guestId" : 1, "status" : "ARRIVED"},
{"guestId" : 1, "status" : "departed"},
{"guestId" : 2, "status" : "Arrived"},
{"guestId" : 2, "status" : "Departed"}
]

expected = ["arrived", "departed"]


def checkInRecords(response, expected):
    for guest_id in {item.get("guestId") for item in response}:
        statuses = [item.get("status").lower() for item in response if item.get("guestId") == guest_id]
        if statuses == expected:
            print(f"{guest_id}")
        else:
            pass
    
    for i, item in enumerate(response):
        if item.get("guestId") == 0 or item.get("guestId") == "":
            print(f"Invalid guestId: {item.get("guestId")}")

        if not item.get("guestId"):
            print(f"{i} is missing guestId")

checkInRecords(response, expected)


#     for i, data in enumerate(response):
#         if data.get("guestId") == 0:
#             print(f"{i}")
#     statuses = [data.get("status") for item in response]
#         print(statuses)

      


# checkInRecords(response)




  # if data.get("guestId") == 0 or data.get("guestId") == "":
        #     print(f"Invalid guestId: {data.get("guestId")}")