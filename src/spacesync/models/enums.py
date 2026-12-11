from enum import Enum


class UserType(str, Enum):
    STUDENT = "Student"
    STAFF = "Staff"
    SYSTEM = "System"


class StatusType(str, Enum):
    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"
    CANCELLED = "Cancelled"
    COMPLETED = "Completed"


def enum_values(enum_cls: type[Enum]) -> list[str]:
    return [member.value for member in enum_cls]
