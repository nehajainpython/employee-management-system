
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeUpdate


def get_employee(employee_id: int, db: Session):

    employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )


    return employee

def update_employee_service(
    employee_id: int,
    employee: EmployeeUpdate,
    db: Session
):

    db_employee = (
        db.query(Employee)
        .filter(Employee.id == employee_id)
        .first()
    )

    if not db_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    existing_employee = (
        db.query(Employee)
        .filter(Employee.email == employee.email)
        .first()
    )

    if existing_employee is not None and existing_employee.id != employee_id:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    if employee.name is not None:
        db_employee.name = employee.name

    if employee.email is not None:
        db_employee.email = employee.email

    db.commit()
    db.refresh(db_employee)

    return db_employee