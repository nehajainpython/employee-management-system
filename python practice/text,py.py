employees = [
    {"name": "John", "salary": 50000},
    {"name": "Sara", "salary": 80000},
    {"name": "Mike", "salary": 65000}
]

Total=0

Total=[Total+emp["salary"] for emp in employees]

print(Total)