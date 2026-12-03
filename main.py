# Application de gestion des tâches (console) - Partie 1

from DS2.main import modifier_tache


taches = []


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Supprimer")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tâche : ").strip()
    if titre == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches.append(titre)
        print("Tâche ajoutée avec succès.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i in range(len(taches)):
            print(f"{i + 1}. {taches[i]}")


def rechercher_tache():
    mot = input("Mot-clé : ").strip().lower()
    trouve = False
    for i in range(len(taches)):
        if mot in taches[i].lower():
            print(f"{i + 1}. {taches[i]}")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée.")
def supprimer_tache():
    afficher_taches()
    if len(taches) == 0:
        return
    saisie = input("Numéro de la tâche à supprimer : ").strip()
    if saisie.isdigit() and 1 <= int(saisie) <= len(taches):
        supprimee = taches.pop(int(saisie) - 1)
        print(f"Tâche supprimée : {supprimee}")
    else:
        print("Erreur : numéro invalide.")


choix = ""
while choix != "0":
    afficher_menu()
    choix = input("Votre choix : ").strip()
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        supprimer_tache()
    elif choix == "5":
        modifier_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Option invalide, veuillez réessayer.")