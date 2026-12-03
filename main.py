# Application de gestion des tâches (console) - Partie 1

taches = []


def afficher_menu():
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher une tâche")
    print("3. Rechercherune tâche")
    print("4. Supprimer une tâche")
    print("5. Modifier une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

def etat(tache):
    return "Terminée" if tache["terminee"] else "À faire"


def demander_numero():
    """Retourne l'indice de la tâche choisie, ou None si le numéro est invalide."""
    saisie = input("Numéro de la tâche : ").strip()
    if saisie.isdigit() and 1 <= int(saisie) <= len(taches):
        return int(saisie) - 1
    print("Erreur : numéro de tâche inexistant.")
    return None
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
def modifier_tache():
    if len(taches) == 0:
        print("Aucune tâche à modifier.")
        return
    afficher_taches()
    i = demander_numero()
    if i is None:
        return
    nouveau = input("Nouveau titre : ").strip()
    if nouveau == "":
        print("Erreur : le titre ne peut pas être vide.")
    else:
        taches[i]["titre"] = nouveau
        print("Tâche modifiée avec succès.")

    def terminer_tache():
    if len(taches) == 0:
        print("Aucune tâche à terminer.")
        return
    afficher_taches()
    i = demander_numero()
    if i is None:
        return
    if taches[i]["terminee"]:
        print("Cette tâche est déjà terminée.")
    else:
        taches[i]["terminee"] = True
        print("Tâche marquée comme terminée.")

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
    elif choix == "6":
        terminer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Option invalide, veuillez réessayer.")

    