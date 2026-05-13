from fastapi import APIRouter
from app.api.v1.endpoints.Admin import (relations_route, users_route)
from app.api.v1.endpoints.Admin import appointments_route
from app.api.v1.endpoints.Admin import auth
from app.api.v1.endpoints.Admin import departments_route
from app.api.v1.endpoints.Admin import doctors_route
from app.api.v1.endpoints.Admin.patients_route import patient_route
from app.api.v1.endpoints.Admin import roles_route
from app.api.v1.endpoints.Admin import symptoms_route
from app.api.v1.endpoints.Admin import users_search


api_route = APIRouter()

api_route.include_router(auth.router, prefix="/auth", tags=["auth"])
api_route.include_router(users_route.user_route, prefix="/user", tags=["user"])
api_route.include_router(users_search.user_search_route, prefix="/user/search", tags=["user"])
api_route.include_router(doctors_route.doctor_route, prefix="/doctor", tags=["doctor"])
api_route.include_router(patient_route, prefix="/patient", tags=["patient"])
api_route.include_router(relations_route.relation_route, prefix="/relation", tags=["relation"])
api_route.include_router(symptoms_route.symptom_route, prefix="/symptom", tags=["symptom"])
api_route.include_router(departments_route.depart_route, prefix="/department", tags=["department"])
api_route.include_router(appointments_route.appoint_route, prefix="/appointment", tags=["appointment"])
api_route.include_router(roles_route.role_route, prefix="/role", tags=["role"])
