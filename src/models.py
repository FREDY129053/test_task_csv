from dataclasses import dataclass, field

@dataclass
class StudentData:
    coffee_spent: list[float] = field(default_factory=list)

AllowReports = [
    "median-coffee",
    "median-mood",
    "sum-sleep",
]