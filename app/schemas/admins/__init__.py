from app.schemas.admins.departments import DepartmentBase, DepartmentCreate, DepartmentRead, DepartmentUpdate
from app.schemas.admins.users import UserBase, UserCreate, UserRead, UserUpdatePut, UserUpdatePatch, Token, TokenData
from app.schemas.admins.doctors import DoctorBase, DoctorCreate, DoctorRead, DoctorUpdate
from app.schemas.admins.patients import PatientBase, PatientCreate, PatientRead, PatientUpdate
from app.schemas.admins.appointments import AppointmentBase, AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.schemas.admins.relations import RelationBase, RelationCreate, RelationRead, RelationUpdate
from app.schemas.admins.symptoms import SymptomBase, SymptomCreate, SymptomRead, SymptomUpdate
from app.schemas.admins.roles import RoleBase, RoleCreate, RoleRead, RoleUpdate