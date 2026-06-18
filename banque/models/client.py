from dataclasses import dataclass, field
from typing import Optional, List

from bson import ObjectId


@dataclass
class Client:
    nom: str
    prenom: str
    email: str
    mot_de_passe: str

    comptes_client: List[ObjectId] = field(default_factory=list)
    _id: Optional[ObjectId] = field(default=None, kw_only=True)

    def __str__(self) -> str:
        return self.prenom + " " + self.nom + ", " + self.email
