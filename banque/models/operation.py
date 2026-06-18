from abc import ABC
from dataclasses import dataclass, field
from datetime import date
from typing import Optional

from bson import ObjectId


@dataclass
class Operation(ABC):
    compte_id: ObjectId
    montant: float
    date_operation: date
    libelle: str
    type_operation: str

    _id: Optional[ObjectId] = field(default=None, kw_only=True)

