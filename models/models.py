from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String,Enum
import enum

Base = declarative_base()


# class UserRole(str, enum.Enum):
#     user = "user"
#     vendor = "vendor"
#     admin = "admin"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    role = Column(String)
    # role = Column(Enum(UserRole), default=UserRole.user)
    password = Column(String)

class BlacklistToken(Base):
    __tablename__ = "blacklist_tokens"

    id = Column(Integer, primary_key=True)
    token= Column(String)
