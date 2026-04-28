from sqlalchemy import or_
from app.models.hostipal.users import User
from sqlalchemy.orm import Session

class UserSearchService:
    def __init__(self, db: Session):
        self.db = db

    def search_users(self, query: str | None):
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
