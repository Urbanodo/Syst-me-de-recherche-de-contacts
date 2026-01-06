import json
import os

# Couleurs pour terminal
class Couleurs:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    PREV = '\033[35m'  # couleur pour affichage arrière
    NEXT = '\033[36m'  # couleur pour affichage avant

# Classe Contact
class Contact:
    def __init__(self, nom, telephone):
        self.nom = nom
        self.telephone = telephone

    def to_dict(self):
        return {"nom": self.nom, "telephone": self.telephone}

    @staticmethod
    def from_dict(d):
        return Contact(d["nom"], d["telephone"])

# Nœud pour liste doublement chaînée
class Node:
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def ajouter(self, contact):
        node = Node(contact)
        if not self.head:
            self.head = self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def supprimer(self, nom):
        current = self.head
        while current:
            if current.contact.nom.lower() == nom.lower():
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                return current.contact
            current = current.next
        return None

    def liste_contacts(self):
        resultats = []
        current = self.head
        while current:
            resultats.append(current.contact)
            current = current.next
        return resultats

    def afficher_suivant(self):
        current = self.head
        if not current:
            print(f"{Couleurs.WARNING}Aucun contact.{Couleurs.ENDC}")
            return
        print(f"\n{Couleurs.NEXT}--- Contacts (Suivant) ---{Couleurs.ENDC}")
        print(f"{'Nom':<20} | {'Téléphone':<12}")
        print("-" * 35)
        while current:
            print(f"{Couleurs.OKGREEN}{current.contact.nom:<20}{Couleurs.ENDC} | {current.contact.telephone:<12}")
            current = current.next

    def afficher_precedent(self):
        current = self.tail
        if not current:
            print(f"{Couleurs.WARNING}Aucun contact.{Couleurs.ENDC}")
            return
        print(f"\n{Couleurs.PREV}--- Contacts (Précédent) ---{Couleurs.ENDC}")
        print(f"{'Nom':<20} | {'Téléphone':<12}")
        print("-" * 35)
        while current:
            print(f"{Couleurs.OKGREEN}{current.contact.nom:<20}{Couleurs.ENDC} | {current.contact.telephone:<12}")
            current = current.prev

def recherche_sous_chaine(contacts_list, mot_cle):
    resultat = []
    current = contacts_list.head
    while current:
        if mot_cle.lower() in current.contact.nom.lower():
            resultat.append(current.contact)
        current = current.next
    return resultat

def numero_valide(telephone):
    return telephone.isdigit() and len(telephone) == 10

def sauvegarder(contacts_liste, fichier="contacts.json"):
    contacts = [c.to_dict() for c in contacts_liste.liste_contacts()]
    with open(fichier, "w") as f:
        json.dump(contacts, f)

def charger(contacts_liste, contacts_table, fichier="contacts.json"):
    if os.path.exists(fichier):
        with open(fichier, "r") as f:
            data = json.load(f)
            for d in data:
                contact = Contact.from_dict(d)
                contacts_liste.ajouter(contact)
                contacts_table[contact.nom.lower()] = contact

def menu():
    contacts_liste = DoublyLinkedList()
    contacts_table = {}
    charger(contacts_liste, contacts_table)

    while True:
        print(f"\n{Couleurs.OKCYAN}--- Gestion des contacts ---{Couleurs.ENDC}")
        print("1. Ajouter un contact")
        print("2. Rechercher par mot-clé")
        print("3. Rechercher par nom exact")
        print("4. Afficher contacts (Suivant)")
        print("5. Afficher contacts (Précédent)")
        print("6. Supprimer un contact")
        print("7. Sortie")

        option = input("Saisissez l'option : ").strip()

        if option == "1":
            nom = input("Nom : ").strip()
            if nom.lower() in contacts_table:
                print(f"{Couleurs.WARNING}⚠ Ce contact existe déjà !{Couleurs.ENDC}")
                continue
            telephone = input("Téléphone (10 chiffres) : ").strip()
            if not numero_valide(telephone):
                print(f"{Couleurs.FAIL}⚠ Numéro invalide. Il doit contenir 10 chiffres.{Couleurs.ENDC}")
                continue
            contact = Contact(nom, telephone)
            contacts_liste.ajouter(contact)
            contacts_table[nom.lower()] = contact
            sauvegarder(contacts_liste)
            print(f"{Couleurs.OKGREEN}✅ Contact ajouté.{Couleurs.ENDC}")

        elif option == "2":
            mot_cle = input("Mot-clé de recherche : ").strip()
            resultats = recherche_sous_chaine(contacts_liste, mot_cle)
            if resultats:
                resultats.sort(key=lambda x: x.nom.lower())
                print(f"\n{Couleurs.HEADER}--- Résultats de la recherche ---{Couleurs.ENDC}")
                print(f"{'Nom':<20} | {'Téléphone':<12}")
                print("-" * 35)
                for c in resultats:
                    print(f"{Couleurs.OKGREEN}{c.nom:<20}{Couleurs.ENDC} | {c.telephone:<12}")
            else:
                print(f"{Couleurs.WARNING}Aucune correspondance trouvée.{Couleurs.ENDC}")

        elif option == "3":
            nom = input("Nom exact à rechercher : ").strip().lower()
            contact = contacts_table.get(nom)
            if contact:
                print(f"\n{Couleurs.HEADER}--- Contact trouvé ---{Couleurs.ENDC}")
                print(f"{'Nom':<20} | {'Téléphone':<12}")
                print("-" * 35)
                print(f"{Couleurs.OKGREEN}{contact.nom:<20}{Couleurs.ENDC} | {contact.telephone:<12}")
            else:
                print(f"{Couleurs.WARNING}Contact non trouvé.{Couleurs.ENDC}")

        elif option == "4":
            contacts_liste.afficher_suivant()

        elif option == "5":
            contacts_liste.afficher_precedent()

        elif option == "6":
            nom = input("Nom du contact à supprimer : ").strip()
            contact = contacts_table.get(nom.lower())
            if contact:
                confirm = input(f"Confirmez la suppression de {contact.nom} ? (O/N) : ").strip().lower()
                if confirm == 'o':
                    contacts_liste.supprimer(nom)
                    contacts_table.pop(nom.lower())
                    sauvegarder(contacts_liste)
                    print(f"{Couleurs.OKGREEN}✅ Contact supprimé.{Couleurs.ENDC}")
                else:
                    print(f"{Couleurs.WARNING}Suppression annulée.{Couleurs.ENDC}")
            else:
                print(f"{Couleurs.WARNING}Contact non trouvé.{Couleurs.ENDC}")

        elif option == "7":
            print(f"{Couleurs.OKCYAN}Sortie...{Couleurs.ENDC}")
            break

        else:
            print(f"{Couleurs.FAIL}Option invalide. Réessayez.{Couleurs.ENDC}")

            def afficher_menu():
                print("Menu fonctionne !")


if __name__ == "__main__":
    menu()
