from app.database.session import SessionLocal
from app.models.employee import Employee


db = SessionLocal()

employee = Employee(
    name="Neha",
    email="neha@gmail.com"
)

db.add(employee)
db.commit()
db.refresh(employee)

print(employee.id)

db.close()