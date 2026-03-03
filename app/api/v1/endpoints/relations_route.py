from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from typing import List

from app.databases.db import get_db
from app.schemas.relations import RelationBase, RelationCreate, RelationRead, RelationUpdate
from app.services.relations_services import RelationsService

relation_route = APIRouter()

@relation_route.post("/", response_model=RelationRead)
async def create_relotion_endpoint(relation: RelationCreate, db: Session = Depends(get_db)):

    new_relation = RelationsService.create_relation(relation, db)

    return new_relation

@relation_route.get("/{relation_id}", response_model=RelationRead)
async def get_relation_id_endpoint(relation_id: int, db: Session = Depends(get_db)):

    db_relation = RelationsService.get_relation_by_id(relation_id, db)

    return db_relation

@relation_route.get("/", response_model=List[RelationRead])
async def get_relation_all_endpoint(db: Session = Depends(get_db)):
    return RelationsService.get_all_relation(db)

@relation_route.put("/{ralation_id}", response_model=RelationRead)
async def update_relation_endpoint(relation_id: int,  relation: RelationUpdate, db: Session = Depends(get_db)):

    update_relation = RelationsService.update_relation(relation_id, relation, db)

    if update_relation is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND, 
            detail = "Relation is not found"
        )
    
    return update_relation

@relation_route.delete("/{relation_id}", response_model=RelationRead)
async def delete_relation_endpoint(relation_id: int, db: Session = Depends(get_db)):

    db_relation = RelationsService.delete_relation(relation_id, db)

    if db_relation is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Relation is not found"
        )

    return db_relation