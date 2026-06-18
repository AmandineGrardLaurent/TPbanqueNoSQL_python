from dataclasses import dataclass

from models.operation import Operation


@dataclass
class Depot(Operation):
    type_operation: str = "depot"
