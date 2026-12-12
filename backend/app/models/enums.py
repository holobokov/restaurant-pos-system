from enum import Enum


class Role(str, Enum):
    WAITER = "WAITER"
    ZONE_STAFF = "ZONE_STAFF"
    SHIFT_MANAGER = "SHIFT_MANAGER"
    OWNER = "OWNER"


class TaskStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    READY = "READY"
    SERVED = "SERVED"
    CANCELLED = "CANCELLED"


class CourseStatus(str, Enum):
    PLANNED = "PLANNED"
    IN_PROGRESS = "IN_PROGRESS"
    READY_TO_SERVE = "READY_TO_SERVE"
    SERVING = "SERVING"
    SERVED = "SERVED"
    COMPLETED_WITH_EXCEPTION = "COMPLETED_WITH_EXCEPTION"
    CANCELLED = "CANCELLED"


class PaymentMethod(str, Enum):
    CASH = "CASH"
    CARD = "CARD"