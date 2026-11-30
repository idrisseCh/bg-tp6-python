#import vu dans le slide 48
import json 

#Note: j'ai utilisee la fonction str() pour concatnnee int et float avec strings

#liste de Dictionnaires vu dans le slide 32
C = [
    {"nom": "compte1", "solde": 1500.0},
    {"nom": "compte2", "solde": 800.0},
    {"nom": "compte3", "solde": 3000.0},
    {"nom": "compte4", "solde": 450.0},
    {"nom": "compte5", "solde": 1200.0}
]

#les fonctions vu dans le slide 40 et 41
def deposer(c: dict, somme: float) -> dict:

   #les conditions vu dans le slide 35
    if somme > 0: 

        # les operateurs arithmitique vu dans le slide 34
        c["solde"] += somme 
        #la fonction print vu dans le slide 24
        print("Depot de " + str(somme) +"€ effectue sur le compte " + c['nom'])  
    else:
        #la fonction print vu dans le slide 24
        print("Erreur: le montant a deposer doit etre positif " + str(somme)) 
    
    return {"compte": c["nom"] , "solde": c["solde"]}

#les fonctions vu dans le slide 40 et 41
def retirer(c: dict, somme: float) -> dict:

   #les conditions vu dans le slide 35  
    if somme > 0 and c["solde"] >= somme:  #les operateurs logique et rationnel vu dans le slide 34
        
        # les operateurs arithmitique vu dans le slide 34
        c["solde"] -= somme  
        #la fonction print vu dans le slide 24
        print("Retrait de " + str(somme) + "€ effectue du compte " + c['nom']) 
    else:
        # Condition imbriquee vu dans le  slide 35
        if somme <= 0: 
            print("Erreur: le montant a retirer doit etre positif " + str(somme))
        else:
            print("Erreur: solde insuffisant sur le compte " + c['nom']) 
    
    return  {"compte": c["nom"], "solde": c["solde"]}

#les fonctions vu dans le slide 40 et 41
def afficher(c: list) -> dict:

    #les affectations vu dans le slide 23
    total = 0 
    
    # Parcours de la liste de comptes (slide 38: Boucle for)
    for compte in c:
        # les operateurs arithmitique vu dans le slide 34
        total += compte["solde"] 

    #la fonction print vu dans le slide 24
    print("Solde total des " + str(len(c)) + " comptes: " + str(total) + "€") 
    
    return {"total": total}

#les fonctions vu dans le slide 40 et 41
def filtre1000(c: list) -> list:
   
    # Filtrage avec list comprehension (slide 39: List comprehensions)
    comptes_filtres = [compte for compte in c if compte["solde"] >= 1000]  

    #les listes vu dans le slide 26
    resultat = [] 

    #slide 38: Boucle for
    for compte in comptes_filtres:  
        # Ajout du compte formate (slide 27: Ajout a une liste)
        resultat.append({"compte": compte["nom"], "solde": compte["solde"]})
    
    return resultat

#les fonctions vu dans le slide 40 et 41
def trier_comptes(c: list) -> list:
  
    # Tri decroissant avec sorted() (slide 42: Tri avec sorted)
    comptes_tries = sorted(c, key=lambda x: x["solde"], reverse=True)  

    #les listes vu dans le slide 26
    resultat = []  

    #slide 38: Boucle for
    for compte in comptes_tries:  
        #slide 27: Ajout a une liste
        resultat.append({"compte": compte["nom"], "solde": compte["solde"]})

    #la fonction print vu dans le slide 24
    print("Comptes tries par solde decroissant:")
    for compte in comptes_tries:
        print("  - " + compte['nom'] + ":" + str(compte['solde']) + "€")  
    
    return resultat

if __name__ == "__main__":
    #la fonction print vu dans le slide 24
    print("\n1. Situation initiale des comptes:") 
    #slide 38: Boucle for
    for compte in C:  
        print("  - " + compte['nom'] + ":" + str(compte['solde']) +  "€")  

    #la fonction print vu dans le slide 24
    print("\n2. Operations sur les comptes:")  
    print("\n  Depot sur compte1:")
    result_depot = deposer(C[0], 500.0)  #les affectations vu dans le slide 23
    print(json.dumps(result_depot))  # Conversion en JSON (slide 33)
    
    print("\n  Retrait sur compte2:")
    result_retrait = retirer(C[1], 300.0)  
    print(json.dumps(result_retrait))  
    
    print("\n  Tentative de retrait trop eleve sur compte4:")
    result_retrait_echoue = retirer(C[3], 1000.0)  
    print(json.dumps(result_retrait_echoue))  
    
    print("\n3. Solde total des comptes:")
    result_total = afficher(C)  
    print(json.dumps(result_total))  
    
    print("\n4. Comptes avec solde >= 1000€:")
    result_filtre = filtre1000(C)  
    print(json.dumps(result_filtre)) 
    
    print("\n5. Tri des comptes par solde decroissant:")
    result_trie = trier_comptes(C) 
    print(json.dumps(result_trie)) 