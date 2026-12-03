import donnees
import donnees_completes
from math import sqrt


def salaire_moyen_condition(employes, champ, valeur):
    """Renvoie le salaire moyen des employes ayant val comme valeur associée
    au champ donné en argument. Si le nombre d'employés considéré est nul,
    cette fonction renvoie None."""
    somme_salaires_selection = 0
    nbre_salaires_selection = 0
    for employe in employes:
        if employe[champ] == valeur:
            somme_salaires_selection += employe['salaire']
            nbre_salaires_selection += 1
    if nbre_salaires_selection == 0:
        return None
    else:
        return somme_salaires_selection / nbre_salaires_selection


def test_salaire_moyen_condition():
    e = donnees.employes
    assert salaire_moyen_condition([], 'sexe', 'F') == None
    assert salaire_moyen_condition(e, 'sexe', 'F') == 2400.0
    assert salaire_moyen_condition(e, 'etudes', 3) == 2550.0
    assert salaire_moyen_condition(e, 'etudes', 12) == None


def effectif_par_sexe(employes):
    """Renvoie un dictionnaire ayant deux clés 'F' et 'M' associée
    respectivement au nombre d'employées femmes et au nombre d'employés hommes
    dans les données en arguments."""
    # On initialise le dictionnaire résultat avec les effectifs à 0.
    res = {'F': 0, 'M': 0}
    # On parcourt la liste de dictionnaires des employés.
    for employe in employes:
        # Si l'employé courant est une femme,
        if employe['sexe'] == 'F':
            # on incrémente l'effectif des femmes.
            res['F'] += 1
        else: # Sinon (l'employé courant et un homme),
            # on incrémente l'effectif des hommes.
            res['M'] += 1
    return res


def test_effectif_par_sexe():
    e = donnees.employes
    assert effectif_par_sexe([]) == {'F': 0, 'M': 0}
    assert effectif_par_sexe(e) == {'F': 3, 'M': 3}


def calcul_ecart_sexe(employes):
    """Renvoie l'écart de salaire en pourcentage pour les femmes par rapport
    aux hommes."""
    moy_h = salaire_moyen_condition(employes, 'sexe', 'M')
    #moy_f = salaire_moyen_condition('employes', 'sexe', 'F')
    # ligne corrigée : retrait des guillemets 
    moy_f = salaire_moyen_condition(employes, 'sexe', 'F')
    # branchement conditionnel ajouté permet de traiter le cas où un seul sexe
    # est présent
    if moy_h == None or moy_f == None:
        return None
    #return moy_h - moy_f
    # ligne corrigée : formule correcte
    return (moy_h - moy_f) / moy_h * 100


def test_calcul_ecart_sexe():
    assert calcul_ecart_sexe([]) == None
    assert calcul_ecart_sexe(donnees.femmes) == None
    assert calcul_ecart_sexe(donnees.hommes) == None
    e = donnees.employes
    assert calcul_ecart_sexe(e) >= 0 and calcul_ecart_sexe(e) <= 100


# Attribution d'un premier salaire après embauche par les k plus proches
# voisins


def sexe_vers_entier(e):
    if e['sexe'] == 'F':
        return 1
    else:
        return -1


def distance(e1, e2):
    """Renvoie la mesure de distance entre deux personnes."""
    s = 0
    # La variable "sexe" n'est pas pertinente pour le calcul de la distance.
    #s = s + (sexe_vers_entier(e1) - sexe_vers_entier(e2))**2
    s = s + (e1['experience'] - e2['experience'])**2
    s = s + (e1['etudes'] - e2['etudes'])**2
    return sqrt(s)


def k_plus_proches(k, employes, e):
    """Renvoie les k employes les plus proches de e par la distance définie au
    dessus."""
    e_d = [(distance(e, employes[i]), i) for i in range(len(employes))]
    e_d.sort() # va trier en premier sur la distance
    voisins = []
    for i in range(k):
        voisins.append(employes[e_d[i][1]])
    return voisins


def salaire_moyen(employes):
    """Renvoie le salaire moyen pour une liste d'employes"""
    if len(employes) == 0:
        return None
    s = sum(e['salaire'] for e in employes)
    return s/len(employes)


def salaire_par_proximite(employes, e):
    """Prend en entrée une liste d'employés et un dictionnaire comportant les
    champs experience, etudes et sexe et renvoie le salaire le plus proche en
    moyennant les 3 plus proches voisins."""
    voisins = k_plus_proches(3, employes, e)
    return salaire_moyen(voisins)


# si ce fichier de programme est directement exécuté
if __name__ == '__main__':
    emps = donnees_completes.employes
    print("Question 1.")
    print('Salaire moyen des femmes :')
    print(salaire_moyen_condition(emps, 'sexe', 'F'))
    print('Salaire moyen des hommes :')
    print(salaire_moyen_condition(emps, 'sexe', 'M'))
    print()
    print("Question 4.")
    e1 = {'experience': 3, 'etudes': 3, 'sexe': 'F'}
    e2 = {'experience': 3, 'etudes': 3, 'sexe': 'M'}
    print("Salaire de l'employé femme :")
    print(salaire_par_proximite(emps, e1))
    print("Salaire de l'employé homme :")
    print(salaire_par_proximite(emps, e2))