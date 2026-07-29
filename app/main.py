from fastapi import FastAPI
from app.api.employee import router as employee_router


app = FastAPI()

print(employee_router.routes)

app.include_router(employee_router)