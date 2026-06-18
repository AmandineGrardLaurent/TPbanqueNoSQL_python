from datetime import datetime
from typing import TypeVar

from pymongo.database import Database
from models.client import Client
from models.compteBancaire import CompteBancaire
from models.retrait import Retrait
from models.virement import Virement

T = TypeVar("T")


class BanqueService:
    def __init__(self, db_banque: Database):
        self.db_banque = db_banque

    # RECHERCHES

    def recherche_client(self) -> Client:
        recherche = input("Mot-clé (Email ou Nom): ").strip()
        client = self.db_banque["clients"].find_one(
            {"$or": [{"email": recherche}, {"nom": recherche}]})

        return client

    def recherche_compte(self) -> CompteBancaire:
        recherche = input("Numéro de compte : ").strip()
        compte = self.db_banque["comptes"].find_one({"numero_compte": recherche})

        return compte

    # SUPPRESSION

    def supprimer_client(self) -> None:
        client = self.recherche_client()
        if client:
            self.db_banque["clients"].delete_one({"_id": client["_id"]})
            print("Le client a été supprimé.")
        else:
            print("Client inexistant.")

    def supprimer_compte(self) -> None:
        compte = self.recherche_compte()
        if compte:
            self.db_banque["comptes"].delete_one({"_id": compte["_id"]})
            print("Le compte a été supprimé.")
        else:
            print("Compte inexistant.")

    # CREATION

    def ajouter_client(self) -> None:
        nom = input("Nom : ").strip()
        prenom = input("Prénom : ").strip()
        email = input("Email : ").strip()
        mot_de_passe = input("Mot de passe : ").strip()

        self.db_banque["clients"].insert_one(
            {"nom": nom, "prenom": prenom, "email": email, "mot_de_passe": mot_de_passe})

        client = self.db_banque["clients"].find_one(
            {"$and": [{"nom": nom}, {"prenom": prenom}, {"email": email}, {"mot_de_passe": mot_de_passe}]})
        if client:
            print("Client enregistré.")
        else:
            print("Erreur lors de l'enregistrement.")

    def ajouter_compte(self) -> None:
        numero_compte = input("Numero de compte : ").strip()
        solde = float(input("Solde : ").strip())
        print("Nom ou email du client : ")
        client = self.recherche_client()
        date_creation = datetime.now()

        if client:
            client_id = client["_id"]
            self.db_banque["comptes"].insert_one(
                {"numero_compte": numero_compte, "solde": solde, "date_creation": date_creation,
                 "client_id": client_id})

        compte = self.db_banque["comptes"].find_one({"numero_compte": numero_compte})
        if compte:
            print("Compte enregistré.")
        else:
            print("Erreur lors de l'enregistrement.")

    # AFFICHAGE

    @staticmethod
    def afficher_items(items: list, cls: type[T]) -> None:
        for item in items:
            print(cls(**item))

    # OPERATIONS

    def debiter_compte(self) -> None:
        compte_db = self.recherche_compte()

        if compte_db:
            compte = CompteBancaire(**compte_db)
            montant = float(input("Montant à retirer : "))
            libelle = input("Libellé : ")

            nouveau_solde = compte.debiter(montant)

            if nouveau_solde is not None:
                # Mise à jour du compte dans la collection comptes de la bdd
                self.db_banque["comptes"].update_one({"_id": compte._id}, {"$set": {"solde": compte.solde}})

                # Enregistrement de l'opération dans la collection operations de la bdd
                nouvelle_operation = Retrait(
                    compte_id=compte._id,
                    montant=-montant,
                    date_operation=datetime.now(),
                    libelle=libelle)

                self.db_banque["operations"].insert_one(
                    {"compte_id": nouvelle_operation.compte_id,
                     "montant": nouvelle_operation.montant,
                     "date_operation": nouvelle_operation.date_operation,
                     "libelle": nouvelle_operation.libelle,
                     "type_operation": nouvelle_operation.type_operation})

                print(f"Retrait effectué. Nouveau solde : {compte.solde}€")
        else:
            print("Compte inexistant.")

    def crediter_compte(self) -> None:
        compte_db = self.recherche_compte()

        if compte_db:
            compte = CompteBancaire(**compte_db)
            montant = float(input("Montant à créditer : "))
            libelle = input("Libellé : ")

            nouveau_solde = compte.crediter(montant)

            if nouveau_solde is not None:
                # Mise à jour du compte dans la collection comptes de la bdd
                self.db_banque["comptes"].update_one({"_id": compte._id}, {"$set": {"solde": compte.solde}})

                # Enregistrement de l'opération dans la collection operations de la bdd
                nouvelle_operation = Retrait(
                    compte_id=compte._id,
                    montant=montant,
                    date_operation=datetime.now(),
                    libelle=libelle)

                self.db_banque["operations"].insert_one(
                    {"compte_id": nouvelle_operation.compte_id,
                     "montant": nouvelle_operation.montant,
                     "date_operation": nouvelle_operation.date_operation,
                     "libelle": nouvelle_operation.libelle,
                     "type_operation": nouvelle_operation.type_operation})

                print(f"Depôt effectué. Nouveau solde : {compte.solde}€")
        else:
            print("Compte inexistant.")

    def virement_entre_2_comptes(self) -> None:
        compte_source_input = input("Numéro du compte source: ").strip()
        compte_source_db = self.db_banque["comptes"].find_one({"numero_compte": compte_source_input})

        # Vérification de l'existence du compte source
        if not compte_source_db:
            print("Compte source inexistant. Opération annulée.")
            return

        compte_destinataire_input = input("Numéro du compte destinataire: ").strip()
        compte_destinataire_db = self.db_banque["comptes"].find_one({"numero_compte": compte_destinataire_input})

        # Vérification de l'existence du compte destinataire
        if not compte_destinataire_db:
            print("Compte destinataire inexistant. Opération annulée.")
            return

        montant = float(input("Montant du virement : "))
        libelle = input("Libellé : ")

        compte_source = CompteBancaire(**compte_source_db)
        compte_destinataire = CompteBancaire(**compte_destinataire_db)

        # Mise à jour des soldes des 2 comptes
        compte_source.debiter(montant)
        compte_destinataire.crediter(montant)

        # Enregistrement de l'opération dans la collection operations de la bdd
        nouvelle_operation = Virement(
            compte_id=compte_source._id,
            compte_destinataire=compte_destinataire._id,
            montant=-montant,
            date_operation=datetime.now(),
            libelle=libelle)

        self.db_banque["operations"].insert_one({
            "compte_id": nouvelle_operation.compte_id,
            "compte_destinataire": nouvelle_operation.compte_destinataire,
            "montant": nouvelle_operation.montant,
            "date_operation": nouvelle_operation.date_operation,
            "libelle": nouvelle_operation.libelle,
            "type_operation": nouvelle_operation.type_operation
        })

        # Mise à jour du compte source sur la bdd
        self.db_banque["comptes"].update_one(
            {"_id": compte_source._id},
            {"$set": {"solde": compte_source.solde}}
        )

        # Mise à jour du compte destinataire sur la bdd
        self.db_banque["comptes"].update_one(
            {"_id": compte_destinataire._id},
            {"$set": {"solde": compte_destinataire.solde}}
        )

        print(f"Virement effectué.")
