
case = {"case_id": "C-1002", "order_id": "O-5002", "order_status": "SHIPPED", "promised_date": "2025-03-07"}

print(case.get("order_staus"))  # --> None (Incorrect key, returns None)
case["order_status"] = "Delivered"  # --> Not the same as "DELIVERED" (case-sensitive)
print(case["order_status"] in {"DELIVERED", "CANCELLED"}) # False
print(case["order_staus"]) # Throws Error: KeyError: 'order_staus' (Incorrect key, raises KeyError)

