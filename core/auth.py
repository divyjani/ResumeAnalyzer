from passlib.context import CryptContext
from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from db.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from models.models import BlacklistToken, User
from datetime import datetime, timedelta
import uuid
from jose.exceptions import ExpiredSignatureError


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")
SECRET_KEY="secret"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password):
    print("TELL:", type(password))
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)

def generate_token(data,expire_time:int):
    print("DATA:", data)
    result=data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expire_time)
    result.update({"exp": expire,
    "jti": str(uuid.uuid4())
    })
    token=jwt.encode(result, SECRET_KEY, algorithm="HS256")
    # print("GENERATED TOKEN:", token)
    return token


def refresh_token(data):
    token=generate_token(data,60*24*7)
    return token

#verifying token and give us the data inside the token(payload:{user_id,exp,jti})
def verify_token(token):
    # try:
   
    try:
        print("VERIFYING TOKEN:", token)
       
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        print("PAYLOAD:", payload)
        return payload
    except ExpiredSignatureError:
        raise Exception("Token expired, please login again")
    except JWTError:
        raise Exception("Invalid token")
    # except JWTError:
    #     raise HTTPException(status_code=401, detail="Invalid token")

#extra layer of security to check if the token is blacklisted or not
async def verify_user(tokens: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    payload = verify_token(tokens)
    result = await db.execute(
            select(BlacklistToken).where(BlacklistToken.token == payload["jti"])
        )
    blacklisted = result.scalar_one_or_none()

    if blacklisted:
        raise HTTPException(status_code=402, detail="Token revoked")

    return payload


#Role based access control helps a lot 
def require_role(roles: list):
    def checker(user=Depends(verify_user)):
        if user["role"] not in roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return user
    return checker

# def require_role(roles: list,db: AsyncSession = Depends(get_db)):
#     async def checker(token: str = Depends(oauth2_scheme)):
#         user_id = verify_token(token)
#         result = await db.execute(select(User).where(User.id == user_id["user_id"]))
#         user = result.scalar_one_or_none()


#         if user.role not in roles:
#             raise HTTPException(status_code=403, detail="Access denied")
#         return user
#         # if user["role"] not in roles:
#         #     raise HTTPException(status_code=403, detail="Access denied")
#         # return user
#     return checker