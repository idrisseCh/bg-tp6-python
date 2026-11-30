#import vu dans le slide 48
import json

#les commentaires vu dans le slide 23
#les listes vu dans le slide 26
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3)
]

#les fonctions vu dans le slide 40 et 41
def B(moyenne: float) -> bool:

    #les operateurs Rationnels vu dans le slide 34
    return moyenne >= 10.0

#les fonctions vu dans le slide 40 et 41
def A(students: list) -> list:

   #les listes vu dans le slide 26
    resultat = []
    
    #les Boucles vu dans le slide 38
    for student in students:

        #les affectations vu dans le slide 23
        mat = student[0]
        note1 = student[3]
        note2 = student[4]
        
        # les operateurs arithmitique vu dans le slide 34
        moyenne = (note1 + note2) / 2
        
        # Appel de la fonction B (vu dans le slide 40: Appel de fonction)
        #les conditions vu dans le slide 35
        if B(moyenne):
            resultat.append({"mat": mat, "result": "ADMIS"})
        else:
            resultat.append({"mat": mat, "result": "AJOURNE"})
    
    return resultat


#les fonctions vu dans le slide 40
def C():
   
    # Vu dans le slide 30: Boucle for
    for student in students:
        mat = student[0]
        note1 = student[3]
        note2 = student[4]

        # les operateurs arithmitique vu dans le slide 34
        moyenne = (note1 + note2) / 2
        
        # Appel de la fonction B (vu dans le slide 40: Appel de fonction)
        est_admis = B(moyenne)
        
        # Affichage formate (vu dans le slide 35: Fonction print)
        #les conditions vu dans le slide 35
        if est_admis:
            print(str(mat) + ": ADMIS")
        else:
            print(str(mat) + ": AJOURNE")

#les conditions vu dans le slide 35
if __name__ == "__main__":
    resultat_json = A(students)
    print(json.dumps(resultat_json))
    
    
    
   
    
    
   