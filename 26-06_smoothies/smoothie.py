class BoutiqueSmoothie:

    def __init__(self, liste_fruits_disponibles):
        self.liste_fruits_disponibles = liste_fruits_disponibles
        self.db_smoothies = {
            "Tropical": ["Mangue", "Ananas", "Banane"],
            "Rouge": ["Fraise", "Framboise", "Cerise"],
            "Vert": ["Kiwi", "Pomme verte", "Menthe"],
            "Agrume": ["Orange", "Citron", "Pamplemousse"],
            "Exotique": ["Papaye", "Fruit de la passion", "Noix de coco"],
            "Tropical citron": ["Mangue", "Ananas", "Citron"],
            "Rouge kiwi": ["Fraise", "Framboise", "Kiwi"],
            "Exotique rouge": ["Papaye", "Fraise", "Fruit de la passion"],
            "Vert citron": ["Kiwi", "Pomme verte", "Citron"],
            "Soleil couchant": ["Mangue", "Fraise", "Pamplemousse"]
        }

    ##### QUESTION 1 ##########################################################
    def smoothie_possible(self, nom_smoothie):
        """Renvoie True si le smoothie peut être préparé avec les fruits
        disponibles, False sinon."""
        # 1. On vérifie que le smoothie fait partie de la BD des smoothies.
        if nom_smoothie not in self.db_smoothies:
            return False
        # 2. On récupère la liste de fruits du smoothie (sa recette).
        fruits_smoothie = self.db_smoothies[nom_smoothie]
        # 3. On vérifie que chacun de ces fruits est disponible dans la
        # boutique.
        for fruit in fruits_smoothie:
            # si le fruit n'est pas disponible dans la boutique,
            if fruit not in self.liste_fruits_disponibles:
                return False
        # 4. Si tous les fruits du smoothie sont disponibles
        return True

    ##### QUESTION 2 ##########################################################
    def liste_smoothies_possibles(self):
        """Renvoie la liste des smoothies pouvant être préparés avec les
        fruits disponibles."""
        res = []
        # On parcourt les noms des smoothies de la BDD de smoothies.
        for nom_smoothie in self.db_smoothies:
            # Si le smoothie est possible,
            if self.smoothie_possible(nom_smoothie):
                # on l'ajoute à la liste des smoothies possibles.
                #res.append(nom_smoothie) # syntaxe alternative
                res += [nom_smoothie]
        return res

    ##### QUESTION 3 ##########################################################
    def score_proximité(self, nom1, nom2):
        """Renvoie le nombre de fruits communs entre deux smoothies."""
        # compteur comptant le nombre de fruits communs aux deux smoothies
        nb = 0
        # On récupère la liste de fruits de chaque smoothie.
        fruits1 = self.db_smoothies[nom1]
        fruits2 = self.db_smoothies[nom2]
        # On parcourt la liste des fruits du smoothie 1.
        for fruit in fruits1:
            # On vérifie pour chaque fruit s'il est présent dans la liste des
            # fruits du smoothie 2.
            if fruit in fruits2:
                # Si oui, on incrémente le compteur.
                nb += 1
        return nb

    def plus_proche_possible(self, nom_smoothie_ref):
        """Renvoie le nom du smoothie le plus proche de nom_smoothie_ref en
        termes de fruits communs parmi les smoothies possibles. En cas
        d'égalité, reenvoie le premier trouvé."""
        max_communs = 0
        smoothie_proche = None
        #for nom_smoothie in self.db_smoothies:
        # Il fallait parcourir uniquement les smoothies que l'on peut préparer
        # avec les fruits de la boutique.
        for nom_smoothie in self.liste_smoothies_possibles():
            nb_communs = self.score_proximité(nom_smoothie_ref, nom_smoothie)
            #if nb_communs > max_communs:
            # Il fallait se prémunir de l'autocomparaison : compter le nombre
            # de fruits communs d'un smoothie avec lui même.
            if nb_communs > max_communs and nom_smoothie != nom_smoothie_ref:
                max_communs = nb_communs
                smoothie_proche = nom_smoothie
        return smoothie_proche

    def affichage_possibles(self):
        """Affiche les smoothies possibles."""
        smoothies = self.liste_smoothies_possibles()
        print("Smoothies possibles avec les fruits disponibles :")
        for smoothie in smoothies:
            print(smoothie)
        print("Alternative aux autres smoothies :")
        for smoothie in self.db_smoothies:
            if smoothie not in smoothies:
                proche = self.plus_proche_possible(smoothie)
                if proche != None:
                    print(f"Pour le smoothie {smoothie}, essayez {proche}.")
                else:
                    print(f"Pour le smoothie {smoothie}, aucun smoothie proche disponible.")

###############################################################################
#  Fonctions de test                                                          #
###############################################################################

def test_smoothie_possible():
    boutique = BoutiqueSmoothie(
        ["Mangue", "Ananas", "Banane", "Fraise", "Citron"])
    assert boutique.smoothie_possible("Tropical") == True
    assert boutique.smoothie_possible("Rouge") == False
    assert boutique.smoothie_possible("rouge") == False


def test_liste_smoothies_possibles():
    boutique1 = BoutiqueSmoothie(
        ["Mangue", "Ananas", "Banane", "Fraise", "Citron"])
    boutique2 = BoutiqueSmoothie(
        ["Fraise", "Framboise", "Cerise", "Kiwi",
         "Orange", "Citron", "Pamplemousse"]
    )
    boutique3 = BoutiqueSmoothie(["Orange", "Mangue", "Papaye"])
    assert boutique1.liste_smoothies_possibles() == [
        "Tropical", "Tropical citron"]
    assert boutique2.liste_smoothies_possibles() == [
        "Rouge", "Agrume", "Rouge kiwi"]
    assert boutique3.liste_smoothies_possibles() == []


def test_score_proximité():
    # On crée une boutique.
    boutique = BoutiqueSmoothie(
            ["Mangue", "Ananas", "Banane", "Fraise", "Citron"])
    # On teste la méthode score_proximité sur cette boutique.
    # assert appel == resultat attendu
    # zéro fruit commun
    assert boutique.score_proximité("Tropical", "Rouge") == 0
    # 1 fruit commun
    assert boutique.score_proximité("Tropical citron", "Vert citron") == 1
    # 2 fruits communs
    assert boutique.score_proximité("Tropical", "Tropical citron") == 2
    # 3 fruits communs
    assert boutique.score_proximité("Tropical", "Tropical") == 3


def test_plus_proche_possible():
    boutique = BoutiqueSmoothie(
        ["Mangue", "Ananas", "Banane", "Fraise",
         "Citron", "Kiwi", "Pomme verte"]
    )
    smoothie_proche = boutique.plus_proche_possible("Tropical")
    assert smoothie_proche == "Tropical citron"

    smoothie_proche2 = boutique.plus_proche_possible("Exotique")
    assert smoothie_proche2 == None

###############################################################################
# QUESTION 5  (code à écrire ci-dessous)                                      #
###############################################################################

# Si ce programme est exécuté en tant que programme principal (directement).
if __name__ == '__main__':
    boutique = BoutiqueSmoothie([
        "Mangue", "Ananas", "Banane", "Fraise", "Citron", "Kiwi", "Pomme verte"
    ])
    boutique.affichage_possibles()