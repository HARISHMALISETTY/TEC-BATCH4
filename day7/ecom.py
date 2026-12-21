ecommerce_data = [
    {"customer": "Harish", "product": "Laptop", "category": "Electronics", "order_amount": 55000, "payment_status": "Success"},
    {"customer": "Rahul", "product": "Mobile", "category": "Electronics", "order_amount": 25000, "payment_status": "Success"},
    {"customer": "Priya", "product": "Shoes", "category": "Fashion", "order_amount": 2500, "payment_status": "Pending"},
    {"customer": "Sneha", "product": "Watch", "category": "Accessories", "order_amount": 4000, "payment_status": "Success"},
    {"customer": "Arjun", "product": "Headphones", "category": "Electronics", "order_amount": 3000, "payment_status": "Failed"},
    {"customer": "Kiran", "product": "Tablet", "category": "Electronics", "order_amount": 18000, "payment_status": "Success"},
    {"customer": "Anjali", "product": "Smart TV", "category": "Electronics", "order_amount": 45000, "payment_status": "Pending"},
    {"customer": "Vijay", "product": "Keyboard", "category": "Accessories", "order_amount": 1500, "payment_status": "Success"},
    {"customer": "Ramesh", "product": "Mouse", "category": "Accessories", "order_amount": 800, "payment_status": "Failed"},
    {"customer": "Divya", "product": "Refrigerator", "category": "Home Appliances", "order_amount": 32000, "payment_status": "Success"},
    {"customer": "Suresh", "product": "Washing Machine", "category": "Home Appliances", "order_amount": 28000, "payment_status": "Success"},
    {"customer": "Meena", "product": "Handbag", "category": "Fashion", "order_amount": 2200, "payment_status": "Pending"},
    {"customer": "Ajay", "product": "Camera", "category": "Electronics", "order_amount": 42000, "payment_status": "Success"},
    {"customer": "Pooja", "product": "Saree", "category": "Fashion", "order_amount": 3500, "payment_status": "Failed"},
    {"customer": "Naveen", "product": "Monitor", "category": "Electronics", "order_amount": 12000, "payment_status": "Success"},
    {"customer": "Swathi", "product": "Smartphone", "category": "Electronics", "order_amount": 30000, "payment_status": "Success"},
    {"customer": "Manoj", "product": "Shoes", "category": "Fashion", "order_amount": 4500, "payment_status": "Pending"},
    {"customer": "Keerthi", "product": "Air Conditioner", "category": "Home Appliances", "order_amount": 38000, "payment_status": "Success"},
    {"customer": "Rohit", "product": "Power Bank", "category": "Electronics", "order_amount": 1800, "payment_status": "Failed"},
    {"customer": "Lakshmi", "product": "Laptop", "category": "Electronics", "order_amount": 65000, "payment_status": "Success"}
]

#1.show only Electronics category products

# for item in ecommerce_data:
#     if item["category"]=="Electronics":
#         print(item)

op=list(filter(lambda x:x["category"]=="Electronics",ecommerce_data))

print(len(op))