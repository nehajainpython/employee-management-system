from fastapi import FastAPI
from app.api.employee import router as employee_router
from app.api.user import router as user_router


app = FastAPI()

print(employee_router.routes)

app.include_router(employee_router)
app.include_router(user_router)