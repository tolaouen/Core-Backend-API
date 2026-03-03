from fastapi import APIRouter
from app.api.v1.endpoints import auth, users_route, appointments_route, patients_route, doctors_route, departments_route, relations_route, roles_route, symptoms_route

api_route = APIRouter()

api_route.include_router(auth.router, prefix="/auth", tags=["auth"])
api_route.include_router(users_route.user_route, profix="/user", tags=["user"])
api_route.include_router(doctors_route.doctor_route)

