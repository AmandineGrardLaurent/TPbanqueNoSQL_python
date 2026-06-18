from dataclasses import dataclass
from bson import ObjectId
from models.operation import Operation


@dataclass(kw_only=True)
class Virement(Operation):
    compte_destinataire: ObjectId
    type_operation: str = "virement"
