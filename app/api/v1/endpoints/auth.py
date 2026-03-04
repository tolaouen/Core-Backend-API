from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.databases.db import get_db
from app.models.users import User
from app.schemas.users import UserBase, UserCreate, UserRead,UserUpdate, Token, TokenData
from app.services.users_services import UserService
from app.auth.deps import get_current_active_user, get_current_user
from app.core.security import create_access_token, verify_password

router = APIRouter()

# Register
@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)

    if service.get_user_by_email(email=user_data.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    if service.get_user_by_username(username=user_data.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    
    user = service.create_user(user=user_data)
    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

# Login 

@router.post("/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user_by_username(form_data.username)

    if not user:
        raise HTTPException(
            status_code=400, 
            detail="Incorrect username or password", 
            headers={"WWW-Authenticate": "Bearer"}
            )

    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")

    if not verify_password(form_data.password, user.password_hashed):   
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": access_token, "token_type": "bearer"}

# Me

@router.get("/me", response_model=UserRead)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# Update    
@router.patch("/update", response_model=UserRead)
async def update_user(user_data: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    service = UserService(db)
    user = service.update_user(user_id=current_user.id, email=current_user.email, user=user_data)
    return user


# Delete



                 






