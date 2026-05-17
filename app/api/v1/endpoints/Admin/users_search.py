from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.databases.db import get_db
from app.schemas.admins.users import UserRead
from app.services.Admin.user_search_service import UserSearchService
from app.auth.permissions import require_roles
from app.utils.response import error_response, ErrorCode

user_search_route = APIRouter()

@user_search_route.get("/", response_model=List[UserRead])
async def search_users_endpoint(
    query: str = None, 
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin"))
):
    service = UserSearchService(db)

    users = service.search_users(query)

    # optional: return 404 if search has no result
    if query and len(users) == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No users found"
        )

    return users
