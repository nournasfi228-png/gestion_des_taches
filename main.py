
print("=== GESTION DES TACHES ===")

taches = []
terminees = []

ch = ""

while ch != "0":
    print("\n1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier")
    print("5. Supprimer")
    print("6. Marquer comme terminee")
    print("0. Quitter")

    ch = input("Saisir votre choix = ")

    if ch == "1":
        tit = input("Saisir un titre = ").strip()

        while tit == "":
            print("Le titre ne doit pas etre vide")
            tit = input("Saisir un titre = ").strip()

        taches.append(tit)
        terminees.append(False)
        print("Tache ajoutee avec succes.")

    elif ch == "2":
        if taches == []:
            print("Aucune tache disponible.")
        else:
            for i in range(len(taches)):
                if terminees[i] == True:
                    etat = "Terminee"
                else:
                    etat = "A faire"

                print(i + 1, ".", taches[i], "-", etat)

    elif ch == "3":
        mot = input("Saisir un mot-cle : ")
        trouve = False

        for i in range(len(taches)):
            if mot.lower() in taches[i].lower():
                print(i + 1, ".", taches[i])
                trouve = True

        if trouve == False:
            print("Aucune tache trouvee.")

    elif ch == "4":
        if taches == []:
            print("Aucune tache disponible.")
        else:
            num = input("Numero de la tache a modifier = ")

            if not num.isdigit():
                print("Numero invalide.")
            elif int(num) < 1 or int(num) > len(taches):
                print("Tache introuvable.")
            else:
                tit = input("Nouveau titre = ").strip()

                if tit == "":
                    print("Le titre ne doit pas etre vide.")
                else:
                    taches[int(num) - 1] = tit
                    print("Tache modifiee avec succes.")

    elif ch == "5":
        if taches == []:
            print("Aucune tache disponible.")
        else:
            num = input("Numero de la tache a supprimer = ")

            if not num.isdigit():
                print("Numero invalide.")
            elif int(num) < 1 or int(num) > len(taches):
                print("Tache introuvable.")
            else:
                rep = input("Confirmer la suppression (oui/non) = ")

                if rep.lower() == "oui":
                    taches.pop(int(num) - 1)
                    terminees.pop(int(num) - 1)
                    print("Tache supprimee avec succes.")
                else:
                    print("Suppression annulee.")

    elif ch == "6":
        if taches == []:
            print("Aucune tache disponible.")
        else:
            num = input("Numero de la tache terminee = ")

            if not num.isdigit():
                print("Numero invalide.")
            elif int(num) < 1 or int(num) > len(taches):
                print("Tache introuvable.")
            else:
                if terminees[int(num) - 1] == True:
                    print("Cette tache est deja terminee.")
                else:
                    terminees[int(num) - 1] = True
                    print("Tache marquee comme terminee.")

    elif ch == "0":
        print("Programme ferme.")

    else:
        print("Choix invalide.")
