from dataclasses import dataclass

from models.operation import Operation


@dataclass
class Retrait(Operation):
    type_operation: str = "retrait"