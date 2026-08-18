
from app.schemas.user import UserCreate, UserLogin,UserResponse,Token
from app.database.dependency import get_db
from fastapi import APIRouter,Depends

from app.services.auth_service import login_user, register_user
from app.dependencies.auth import get_current_user


router=APIRouter(prefix="/users",tags=["Users"])
@router.post("/register",response_model=UserResponse)
def create_user(user:UserCreate,db=Depends(get_db)):


    return register_user(user,db)

@router.post("/login",response_model=Token)
def user_login(user: UserLogin, db=Depends(get_db)):
    return login_user(user, db)



@router.get("/me")
def get_me(current_user = Depends(get_current_user)):
    return current_user    