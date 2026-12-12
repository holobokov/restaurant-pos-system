"""Domain enumerations shared across models, services, and API schemas."""

from enum import Enum


class Role(str, Enum):
    """Staff roles used for authorization across POS and KDS modules."""

    WAITER = "WAITER"
    ZONE_STAFF = "ZONE_STAFF"
    SHIFT_MANAGER = "SHIFT_MANAGER"
    OWNER = "OWNER"


class TaskStatus(str, Enum):
    """Lifecycle states of a single kitchen preparation task."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    READY = "READY"
    SERVED = "SERVED"
    CANCELLED = "CANCELLED"


class CourseStatus(str, Enum):
    """Lifecycle states of a serving course within a table session."""

    PLANNED = "PLANNED"
    IN_PROGRESS = "IN_PROGRESS"
    READY_TO_SERVE = "READY_TO_SERVE"
    SERVING = "SERVING"
    SERVED = "SERVED"
    COMPLETED_WITH_EXCEPTION = "COMPLETED_WITH_EXCEPTION"
    CANCELLED = "CANCELLED"


class PaymentMethod(str, Enum):
    """Supported payment methods for settling a table session."""

    CASH = "CASH"
    CARD = "CARD"
