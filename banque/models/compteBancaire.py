from dataclasses import dataclass, field
from datetime import date
from typing import Optional

from bson import ObjectId


@dataclass
class CompteBancaire:
    client_id: ObjectId
    numero_compte: str
    solde: float
    date_creation: date

    _id: Optional[ObjectId] = field(default=None, kw_only=True)

    def __str__(self):
        return f"Compte n°{self.numero_compte} du client n°{self.client_id}, montant disponible : {self.solde}€"

    def debiter(self, montant: float) -> Optional[float]:
        if 0 < montant <= self.solde:
            self.solde -= montant
            return self.solde
        else:
            print("Solde insuffisant")
            return None

    def crediter(self, montant: float) -> Optional[float]:
        if montant > 0:
            self.solde += montant
            return self.solde
        else:
            print("Saisissez un montant positif.")
            return None

