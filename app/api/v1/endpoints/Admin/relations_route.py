from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from typing import List

from app.databases.db import get_db
from app.schemas.admins.relations import RelationBase, RelationCreate, RelationRead, RelationUpdate
from app.services.Admin.relations_services import RelationsService
from app.utils.response import error_response, ErrorCode

relation_route = APIRouter()

@relation_route.post("/", response_model=RelationRead)
async def create_relation_endpoint(relation: RelationCreate, db: Session = Depends(get_db)):

    service = RelationsService(db)
    
    try:
        return service.create_relation(relation)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@relation_route.get("/{relation_id}", response_model=RelationRead)
async def get_relation_id_endpoint(relation_id: int, db: Session = Depends(get_db)):

    service = RelationsService(db)
    db_relation = service.get_relation_by_id(relation_id)

    return db_relation

@relation_route.get("/", response_model=List[RelationRead])
async def get_relation_all_endpoint(db: Session = Depends(get_db)):
    service = RelationsService(db)
    return service.get_all_relation()

@relation_route.put("/{relation_id}", response_model=RelationRead)
async def update_relation_endpoint(relation_id: int,  relation: RelationUpdate, db: Session = Depends(get_db)):

    service = RelationsService(db)
    update_relation = service.update_relation(relation_id, relation)

    if update_relation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relation not found"
        )
    
    return update_relation

@relation_route.delete("/{relation_id}", response_model=RelationRead)
async def delete_relation_endpoint(relation_id: int, db: Session = Depends(get_db)):

    service = RelationsService(db)
    db_relation = service.delete_relation(relation_id)

    if db_relation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Relation not found"
        )

    return db_relation