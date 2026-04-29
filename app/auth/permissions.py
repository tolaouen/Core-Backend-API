from fastapi import Depends, HTTPException, status

from app.auth.deps import get_current_user
from app.models.hostipal.users import User


def require_roles(*allowed_roles: str):
    """
    Dependency factory to enforce role-based access control.

    Usage:
        @router.get("/admin", dependencies=[Depends(require_roles("admin"))])
        async def admin_only_endpoint():
            ...

        Or to both check role and access the user object:
        async def endpoint(current_user: User = Depends(require_roles("admin"))):
            ...
    """

    if not allowed_roles:
        raise ValueError("At least one role must be provided to require_roles")

    def _dependency(current_user: User = Depends(get_current_user)) -> User:
        role = getattr(current_user, "role", None)
        role_name = getattr(role, "name", None)

        if role_name not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions",
            )

        return current_user

    return _dependency

