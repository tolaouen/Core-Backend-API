from typing import Optional

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.admins.users import User

class UserSearchService:
    def __init__(self, db: Session):
        self.db = db

    def search_users(self, query: Optional[str]):
        # normalize input
        if query:
            query = query.strip()

        # return all users if empty search
        if not query:
            return self.db.query(User).order_by(User.id.desc()).all()

        # search across multiple fields
        users = (
            self.db.query(User)
            .filter(
                or_(
                    User.username.ilike(f"%{query}%"),
                    User.email.ilike(f"%{query}%"),
                    User.first_name.ilike(f"%{query}%"),
                    User.last_name.ilike(f"%{query}%"),
                    User.phone.ilike(f"%{query}%"), 
                )
            )
            .order_by(User.id.desc())
            .all()
        )

        return users
