# _________________________ DONNÉES ________________________
produits = [
    [1, "Laptop", "Électronique", 1000, 120],
    [2, "Souris", "Électronique", 25.5, 50 ],
    [3, "Café  ", "Consommable ", 12.5, 100],
    [4, "Livre Python", "Livre ", 39.0, 35 ]
]

# _________________________FONCTIONS__________________________
#fonction pour ajouter un produit ou stock :
def ajouter_produit(stock, id, nom, categorie, prix, quantite):
    for p in stock:
        if p[0] == id:
            print(" ID déjà existant")
            return
    stock.append([id, nom, categorie, prix, quantite])
    print(" Produit ajouté avec succès")

#fonction pour suprimer un produit ou stock :
def supprimer_produit(stock, id):
    for produit in stock:
        if produit[0] == id:
            stock.remove(produit)
            print(" Produit supprimé")
            return
    print(" Produit introuvable")

#fonction pour rechercher un produit ou stock :
def rechercher_produit(stock, critere, valeur):
    index = {"id": 0, "nom": 1}
    if critere not in index:
        print(" Critère invalide (id ou nom)")
        return []
    resultats = []
    for produit in stock:
        if str(produit[index[critere]]).lower() == valeur.lower():
            resultats.append(produit)
    if resultats:
        afficher_stock(resultats)
    else:
        print(" Aucun produit trouvé")
    return resultats

#fonction pour modifier la quantite de produits  par id :
def modifier_quantite(stock, id, nouvelle_quantite):
    for produit in stock:
        if produit[0] == id:
            produit[4] = nouvelle_quantite
            print(" Quantité modifiée")
            return
    print(" Produit introuvable")

#fonction pour modifier les donnes(id,nom,categorie,prix,quantite) de produits  par id : 
def modifier_donnees(stock, id, champ, nouvelle_valeur):
    """
    champ possible : id, nom, categorie, prix, quantite
    """
    for produit in stock:
        if produit[0] == id:
            if champ == "id":
                # vérifier que le nouvel id n'existe pas
                for p in stock:
                    if p[0] == int(nouvelle_valeur):
                        print(" Nouvel ID déjà existant")
                        return
                produit[0] = int(nouvelle_valeur)
            elif champ == "nom":
                produit[1] = nouvelle_valeur
            elif champ == "categorie":
                produit[2] = nouvelle_valeur
            elif champ == "prix":
                produit[3] = float(nouvelle_valeur)
            elif champ == "quantite":
                produit[4] = int(nouvelle_valeur)
            else:
                print(" Champ invalide")
                return
            print(" Donnée modifiée avec succès")
            return
    print(" Produit introuvable")

#fonction pour calculer la valeur de stock :
def calculer_valeur_stock(stock):
    total = 0
    for produit in stock:
        total += produit[3] * produit[4]
    print(f" Valeur totale du stock : {total} DH")
    return total

#fonction pour afficher toutes les produits de stock :
def afficher_stock(stock):
    print("\nID| Nom    | Catégorie    | Prix | Quantité")
    print("-" * 45)
    for p in stock:
        print(f"{p[0]} | {p[1]} | {p[2]} | {p[3]} | {p[4]}")
    print()

#_____________menu______________

def menu():
    while True:
        print("""   
    _____________menu____________
          1:ajouter un produit
          2:suprimer un produit 
          3:rechercher un produit
          4:modifier la quantite de produits  par id
          5:modifier les donnes(id,nom,categorie,prix,quantite) de produits  par id
          6:calculer la valeur de stock
          7:afficher toutes les produit de stock
          0:quitter
          """)
        
        try:
            choix = int(input("Votre choix : "))
        except ValueError:
            print(" Entrée invalide")
            continue

        if choix == 1:
            try:
                id = int(input("ID : "))
                nom = input("Nom : ")
                categorie = input("Catégorie : ")
                prix = float(input("Prix : "))
                quantite = int(input("Quantité : "))
                ajouter_produit(produits, id, nom, categorie, prix, quantite)
            except ValueError:
                print(" Erreur de saisie")

        elif choix == 2:
            id = int(input("ID du produit : "))
            supprimer_produit(produits, id)

        elif choix == 3:
            critere = input("Rechercher par (id ou nom) : ").lower()
            valeur = input("Valeur : ")
            rechercher_produit(produits, critere, valeur)

        elif choix == 4:
            id = int(input("ID du produit : "))
            qte = int(input("Nouvelle quantité : "))
            modifier_quantite(produits, id, qte)

        elif choix == 5:
            id = int(input("ID du produit : "))
            champ = input("tu peut changer (id ou nom ou categorie ou prix ou quantite): ").lower()
            nouvelle_valeur = input("Nouvelle valeur : ")
            modifier_donnees(produits, id, champ, nouvelle_valeur)

        elif choix == 6:
            calculer_valeur_stock(produits)

        elif choix == 7:
            afficher_stock(produits)

        elif choix == 0:
            print(" Au revoir")
            break

        else:
            print(" Choix invalide")


#_____________ lancement ____________
menu()