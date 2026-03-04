from fastapi import APIRouter
from app.api.v1.endpoints import (auth, users_route, appointments_route, patients_route, doctors_route, departments_route, relations_route, roles_route, symptoms_route)

api_route = APIRouter()

api_route.include_router(auth.router, prefix="/auth", tags=["auth"])
api_route.include_router(users_route.user_route, prefix="/user", tags=["user"])
api_route.include_router(doctors_route.doctor_route, prefix="/doctor", tags=["doctor"])
api_route.include_router(patients_route.patient_route, prefix="/patient", tags=["patient"])
api_route.include_router(relations_route.relation_route, prefix="/relation", tags=["relation"])
api_route.include_router(symptoms_route.symptom_route, prefix="/symptom", tags=["symptom"])
api_route.include_router(departments_route.depart_route, prefix="/department", tags=["department"])
api_route.include_router(appointments_route.appoint_rounte, prefix="/appointment", tags=["appointment"])
api_route.include_router(roles_route.role_route, prefix="/role", tags=["role"])
