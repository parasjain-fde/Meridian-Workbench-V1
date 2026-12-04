
import csv

class Case: # if we define a class, we have to define methods on our own like __init__, __repr__, __eq__ etc. If we use dataclass, these methods are automatically generated for us.
    def __init__(self, case_id, order_id, order_status, promised_date): # called on object creation, initializes the object with the provided values
        self.case_id = case_id
        self.order_id = order_id
        self.order_status = order_status
        self.promised_date = promised_date

    def __repr__(self): # called when we print the object, returns a string representation of the object
        return f"Case({self.case_id!r}, {self.order_status!r}, {self.promised_date!r})" # !r is used to get the string representation of the object (Example of Printed Statement: Case-ID 'C-1102', Order-Status 'SHIPPED', Promised-Date '2025-03-07')

c1 = Case("C-1002", "O-5002", "SHIPPED", "2025-03-07")
c2 = Case("C-1002", "O-5002", "SHIPPED", "2025-03-07")

print(c1==c2) # False as no __eq__ method is defined in the class. It will compare the memory addresses of the two objects, which are different, so it returns False.
print(c1) # Without __repr__ method, it will print the memory address of the object. With __repr__ method, it will print the string representation of the object as defined in the __repr__ method.
print(c1.order_status) # Prints -> SHIPPED

str1 = repr(c1) # without __repr__ method, it will assign the memory address of the object. With __repr__ method, it will assign the string representation of the object as defined in the __repr__ method.
print(str1) # Case('C-1002', 'O-5002', 'SHIPPED', '2025-03-07') if __repr__ method is defined. Otherwise, it will print the memory address of the object.

cases = [] # List of Case Objects

with open("data/cases.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        caseObj = Case(row["case_id"], row["order_id"], row["order_status"], row["promised_date"])
        cases.append(caseObj)
        
print(len(cases))
print(cases[1].case_id)

