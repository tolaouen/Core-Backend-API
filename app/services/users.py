from sqlalchemy.orm import Session
from app.models.users import User
from app.models.doctors import Doctor
from app.models.pantients import Patient
from app.schemas.users import UserCreate, UserRead