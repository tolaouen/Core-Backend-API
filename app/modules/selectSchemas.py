
from enum import Enum

class SymptomStatus(str, Enum):
    formal = "Formal"
    critical = "Critical"
    recovered = "Recovered"

class RelationStatus(str, Enum):
    single = "Single"
    married = "Married"
    divorced = "Divorced"
    widowed = "Widowed"
    separated = "Separated"

class GenderStatus(str, Enum):
    male = "Male"
    female = "Female"
    other = "Other"

class BloodType(str, Enum):
    a_positive = "A+"
    a_negative = "A-"
    b_positive = "B+"
    b_negative = "B-"
    ab_positive = "AB+"
    ab_negative = "AB-"
    o_positive = "O+"
    o_negative = "O-"

class DepartmentStatus(str, Enum):
    busy = "Busy"
    free = "Free"
    closed = "Closed"

class RoomType(str, Enum):
    vip = "VIP"
    normal = "Normal"
    emergency = "Emergency"
    operating = "Operating"
    icu = "ICU"
    general = "General"
    private = "Private"


class Payment_Status(str, Enum):
    bank = "Bank Account"
    qr = "KHQR"

class Order_Status(str, Enum):
    completed = "Completed"
    pending = "Pending"
    process = "Process"
    