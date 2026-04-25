from app.schemas.departments import DepartmentBase, DepartmentCreate, DepartmentRead, DepartmentUpdate
from app.schemas.users import UserBase, UserCreate, UserRead, UserUpdatePut, UserUpdatePatch, Token, TokenData
from app.schemas.doctors import DoctorBase, DoctorCreate, DoctorRead, DoctorUpdate
from app.schemas.patients import PatientBase, PatientCreate, PatientRead, PatientUpdate
from app.schemas.appointments import AppointmentBase, AppointmentCreate, AppointmentRead, AppointmentUpdate
from app.schemas.relations import RelationBase, RelationCreate, RelationRead, RelationUpdate
from app.schemas.symptoms import SymptomBase, SymptomCreate, SymptomRead, SymptomUpdate
from app.schemas.roles import RoleBase, RoleCreate, RoleRead, RoleUpdate