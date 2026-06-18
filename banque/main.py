
from database import Database
from models.client import Client
from models.compteBancaire import CompteBancaire
from service.banqueService import BanqueService


def choix_menu() -> str:
    print("\nQue voulez-vous faire ?\n")
    choix: str = input("/////////// GESTION D'UN CLIENT ///////////\n"
                       "\n[1] Créer un client\n"
                       "[2] Rechercher un client\n"
                       "[3] Modifier un client\n"
                       "[4] Supprimer un client\n"
                       "[5] Lister les clients\n"
                       "\n/////////// GESTION DES COMPTES ///////////\n"
                       "\n[6] Créer un compte\n"
                       "[7] Consulter un compte\n"
                       "[8] Modifier un compte\n"
                       "[9] Supprimer un compte\n"
                       "[10] Lister les comptes\n"
                       "\n/////////// GESTION DES OPERATIONS ///////////\n"
                       "\n[11] Effectuer un dépôt\n"
                       "[12] Effectuer un retrait\n"
                       "[13] Effectuer un virement\n"
                       "[14] Consulter l'historique des opérations\n"
                       )
    return choix


if __name__ == "__main__":

    db_banque = Database().db
    service = BanqueService(db_banque)

    match (choix_menu()):
        case "1":
            service.ajouter_client()
        case "2":
            client = service.recherche_client()
            if client:
                print(Client(**client))
            else:
                print("Client inexistant.")
        #case "3":
        case "4":
            service.supprimer_client()
        case "5":
            clients = db_banque["clients"].find({})
            service.afficher_items(clients, Client)
        case "6":
            service.ajouter_compte()
        case "7":
            compte = service.recherche_compte()
            if compte:
                print(CompteBancaire(**compte))
            else:
                print("Compte inexistant.")
        # case "8":
        case "9":
            service.supprimer_compte()
        case "10":
            comptes = db_banque["comptes"].find({})
            service.afficher_items(comptes, CompteBancaire)
        case "11":
            service.crediter_compte()
        case "12":
            service.debiter_compte()
        case "13":
            service.virement_entre_2_comptes()
        # case "14":
