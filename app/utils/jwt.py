from datetime import datetime, timedelta, timezone

from jose import jwt,JWTError
from app.core.config import settings
from fastapi import HTTPException, status


def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return encoded_jwt

def verify_access_token(token:str):
    try:

        decoded_token=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        sub=decoded_token.get("sub")

        if sub is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token does not contain a user ID")
        return sub
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid token")