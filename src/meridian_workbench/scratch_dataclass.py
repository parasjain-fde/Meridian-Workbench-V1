
from dataclasses import dataclass, field
from enum import StrEnum

"""
__init__ method is automatically generated for us. It initializes the object with the provided values.
__repr__ method is automatically generated for us. It returns a string representation of the object.
__eq__ method is automatically generated for us. It compares two objects of the same class.

"""

@dataclass(frozen=True) # frozen=True makes the dataclass immutable. Once an instance is created, its attributes cannot be modified.
class Case:
    case_id: str
    order_id: str
    order_status: str
    promised_date: str | None = None

@dataclass # @dataclass decorator is used to automatically generate special methods like __init__(), __repr__(), __eq__(), etc. for the class.
class Batch:
    cases: list = field(default_factory=list) # direct assignment of mutable default values (like lists or dictionaries) to dataclass fields is not allowed. Instead, we use field(default_factory=list) to create a new list for each instance of the class. This prevents all instances from sharing the same list.
    dict1: dict = field(default_factory=dict)

a = Case("C-1002", "O-5002", "SHIPPED", "2025-03-07") # create an instance a of the Case dataclass with the provided values for case_id, order_id, order_status, and promised_date.
b = Case("C-1002", "O-5002", "SHIPPED", "2025-03-07") # create another instance b of the Case dataclass with the same values as a.

x, y = Batch(), Batch() # create two instances x and y of the Batch dataclass. Each instance will have its own separate list for cases and its own separate dictionary for dict1.
x.cases.append("C-1002") # append the string "C-1002" to the cases list of the x instance of the Batch dataclass [This will not affect the y instance].
print(x.cases) # Prints -> ['C-1002'] (the cases list of the x instance now contains one element, "C-1002").
print(y.cases) # Prints -> [] (the cases list of the y instance is still empty, as it is a separate list from the x instance's cases list).

# ENUM is a special class that represents a group of constants (unchangeable variables). 
# It is used to define a set of named values, which can be used to represent a specific category or type of data. 
# Enums are useful for improving code readability and maintainability, as they provide meaningful names for values instead of using arbitrary numbers or strings.

# Example of ENUM in Python - OrderStatus Enum class is defined to represent the different statuses an order can have. Each status is represented as a string value.
# Acceptable values for order_status are: "PROCESSING", "SHIPPED", "DELIVERED", "CANCELLED".

# This is also an example of Inheritance in Python
class OrderStatus(StrEnum): # StrEnum is a subclass of Enum that allows the enumeration members to be compared with strings. This means that the members of the OrderStatus enum can be treated as strings, and you can compare them directly with string values.
    PROCESSING = "PROCESSING" # Processing attribute of the OrderStatus enum is assigned the string value "PROCESSING".
    SHIPPED = "SHIPPED" # Shipped attribute of the OrderStatus enum is assigned the string value "SHIPPED".
    DELIVERED = "DELIVERED" # Delivered attribute of the OrderStatus enum is assigned the string value "DELIVERED".
    CANCELLED = "CANCELLED" # Cancelled attribute of the OrderStatus enum is assigned the string value "CANCELLED".

# Benefits

# 1. Typos fail loudly. OrderStatus.SHIPED raises AttributeError immediately, and your IDE and type checker flag it before you run anything.
# 2. One source of truth. The four valid states are defined in one place. Anyone reading the code can see every possible status.
# 3. Validation of external input. Constructing from a raw value rejects anything invalid:
#    OrderStatus("SHIPPED")    # OrderStatus.SHIPPED
#    OrderStatus("SHIPPD")     # ValueError

print(list(OrderStatus)) # Prints -> [<OrderStatus.PROCESSING: 'PROCESSING'>, <OrderStatus.SHIPPED: 'SHIPPED'>, <OrderStatus.DELIVERED: 'DELIVERED'>, <OrderStatus.CANCELLED: 'CANCELLED'>] (the list of all members of the OrderStatus enum, each represented as an instance of the OrderStatus class with its corresponding string value).
print(OrderStatus.CANCELLED) # Prints -> CANCELLED (the CANCELLED member of the OrderStatus enum, represented as an instance of the OrderStatus class).
print(OrderStatus("SHIPPED")) # Prints -> SHIPPED (the SHIPPED member of the OrderStatus enum, represented as an instance of the OrderStatus class).
print(type(OrderStatus.CANCELLED)) # Prints -> <enum 'OrderStatus'> (the type of the CANCELLED member of the OrderStatus enum, which is an instance of the OrderStatus class).
print(type(OrderStatus("SHIPPED"))) # Prints -> <enum 'OrderStatus'> (the type of the SHIPPED member of the OrderStatus enum, which is an instance of the OrderStatus class).
print(OrderStatus("SHIPPED") == OrderStatus.SHIPPED) # Prints -> True (the SHIPPED member of the OrderStatus enum, represented as an instance of the OrderStatus class, is equal to the SHIPPED member of the OrderStatus enum, represented as an instance of the OrderStatus class).
print(OrderStatus("SHIPED")) # Raises ValueError: 'SHIPED' is not a valid OrderStatus (attempting to create an instance of the OrderStatus enum with an invalid string value raises a ValueError, indicating that the provided string is not a valid member of the OrderStatus enum).

