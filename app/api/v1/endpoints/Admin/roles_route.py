from typing import List

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session

from app.auth.permissions import require_roles
from app.databases.db import get_db
from app.schemas.admins.roles import RoleBase, RoleCreate, RoleUpdate, RoleRead
from app.services.Admin.roles_services import RoleService
from app.models.admins.users import User
from app.utils.response import error_response, ErrorCode


role_route = APIRouter()

# Create 
@role_route.post(
    "/",
    response_model=RoleRead,
)
async def create_role_endpoint(
    role: RoleCreate, 
    db: Session = Depends(get_db),
    current_user = Depends(require_roles("admin"))
    
    ):

    service = RoleService(db)
    
    try:
        result = service.create_role(role)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role could not be created"
        )

# Get
@role_route.get(
    "/{role_id}",
    response_model=RoleRead,
    dependencies=[Depends(require_roles("admin"))]
)
async def get_role_id_endpoint(role_id: int, db: Session = Depends(get_db)):
    service = RoleService(db)
    db_role = service.get_role_by_id(role_id)
    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )

    return db_role

# Get by id
@role_route.get(
    "/",
    response_model=List[RoleRead],
    dependencies=[Depends(require_roles("admin"))],
)
async def get_role_all_endpoint(db: Session = Depends(get_db)):
    service = RoleService(db)
    return service.get_all_role()

# Update
@role_route.put(
    "/{role_id}",
    response_model=RoleRead,
    dependencies=[Depends(require_roles("admin"))],
)
async def update_role_endpoint(role_id: int, role: RoleUpdate, db: Session = Depends(get_db)):
    service = RoleService(db)
    db_role = service.update_role(role_id, role)
    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )
    return db_role

# Delete
@role_route.delete(
    "/{role_id}",
    response_model=RoleRead,
    dependencies=[Depends(require_roles("admin"))],
)
async def delete_role_endpoint(role_id: int, db: Session = Depends(get_db)):
    # Check if any users are still using this role
    users_with_role = db.query(User).filter(User.role_id == role_id).all()
    if users_with_role:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role is in use by existing users and cannot be deleted",
        )

    service = RoleService(db)
    db_role = service.delete_role(role_id)

    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found",
        )
    return db_role
