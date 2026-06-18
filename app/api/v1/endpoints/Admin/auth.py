from fastapi import APIRouter, HTTPException, status, Depends, Form
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.databases.db import get_db
from app.models.admins.users import User
from app.schemas.admins.users import UserCreate, UserRead, Token
from app.services.Admin.users_services import UserService
from app.auth.deps import get_current_active_user, get_current_user
from app.core.security import create_access_token, verify_password
from app.utils.response import error_response, ErrorCode

router = APIRouter()

# Register
@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)

    if service.get_user_by_email(email=user_data.email):
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )
    
    if service.get_user_by_username(username=user_data.username):
        raise HTTPException(
            status_code=409,
            detail="Username already registered"
        )
    
    # Registration should always create a regular user (role_id defaults to 1 inside the service).
    user = service.create_user(user=user_data, allow_custom_role=False)
    access_token = create_access_token(data={"sub": str(user.id)})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": f"Welcome {user.first_name or user.last_name} to our application"
    }

# Login

@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Authenticate using form data (x-www-form-urlencoded) as per OAuth2.

    Clients should send `username` and `password` fields in a form.  The
    previously defined :class:`UserLogin` model (JSON body) is no longer used
    here.  ``OAuth2PasswordRequestForm`` automatically pulls the values from
    the request body so the endpoint is compatible with the FastAPI docs
    and third–party tools.
    """

    service = UserService(db)
    user = service.get_user_by_email(form_data.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )

    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="User account is disabled"
        )

    if not verify_password(form_data.password, user.password_hashed):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": str(user.id)})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": f"Welcome back {user.first_name or user.last_name}!"
    }

# Me

@router.get("/me", response_model=UserRead)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user
