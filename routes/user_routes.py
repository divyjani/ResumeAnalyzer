from fastapi import APIRouter,Depends
from models.models import User
from db.db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.user_schema import UserLogin,UserCreate,UserResponse
from services.user_services import create_user,login_user,logout_users
from core.auth import verify_user,require_role
from core.auth import oauth2_scheme
from fastapi import Security

router=APIRouter()

@router.post("/create-user")
async def create_users(data:UserCreate,db: AsyncSession = Depends(get_db)):

    result=await create_user(data,db)

    return {"message": "User created successfully"}

@router.post("/login",response_model=UserResponse)
async def login_users(data:UserLogin,db: AsyncSession = Depends(get_db)):

    result=await login_user(data,db)

    return {"message": "User created successfully", "token": result}

@router.get("/test-auth")
async def test_auth(token: str = Depends(oauth2_scheme)):
    return {"token": token}

@router.post("/logout")
async def logout_user(user: str = Security(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    await logout_users(user, db)
    return {"message": "Logout successful"}

@router.get("/profile")
async def get_profile(user=Security(verify_user)):
    return {"user_id": user["user_id"], "message": "Profile data"}

@router.get("/admin")
async def admin_panel(user=Depends(require_role(["admin"]))):
    return {"message": "Welcome to the admin panel"}