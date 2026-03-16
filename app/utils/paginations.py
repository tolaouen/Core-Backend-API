
from sqlalchemy.orm import Query

def paginate(query: Query, page: int = 1, limit: int = 10):
    total = query.count()

    items = query.offset((page - 1) * limit).limit(limit).all()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "data": items
    }
