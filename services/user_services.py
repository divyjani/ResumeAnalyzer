# from fastapi import Depends
# from sqlalchemy.ext.asyncio import AsyncSession
from models.models import User,BlacklistToken
from core.auth import verify_password,hash_password,generate_token,verify_token
from sqlalchemy.future import select
from fastapi import HTTPException


async def create_user(data,db):
    # print(data,"pass:"+data.password)
    # print("PASSWORD:", data.password)
    # print("LEN:", len(data.password))
    # print("BYTES:", len(data.password.encode("utf-8")))
    user = await db.execute(select(User).where(User.email == data.email))
    # user = user.scalars().first()
    # print("USER:", user.scalars().one_or_none())
    if user.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    password_hash=hash_password(data.password)
    user = User(name=data.name, email=data.email,role=data.role, password=password_hash)
    db.add(user)
    await db.commit()
    await db.refresh(user)

    return user

async def login_user(data, db):

    

    res=await db.execute(select(User).where(User.email == data.email))
    user = res.scalars().first()
    if not user:
        return {"error": "Invalid email or password"}

    if verify_password(data.password, user.password):
        token = generate_token({"user_id": user.id}, expire_time=15)
        print("TOKEN:", token)
        return token

    return {"error": "Invalid email or password"}

# async 
async def logout_users(user, db):
    # blacklist_token=BlacklistToken(token=token)
    # db.add(blacklist_token)
    # await db.commit()
    # return {"message": "Logout successful"}
    users=verify_token(user)
    print("USER:", users)
    jti = users["jti"]
    print("JTI:", jti)
    db.add(BlacklistToken(token=jti))
    await db.commit()

    return {"message": "Logged out"}