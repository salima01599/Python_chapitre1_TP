from math import pi

class Cercle:
    def __init__(self, rayon: float): 
        self.rayon = rayon

    @property
    def rayon(self) -> float:
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        self._rayon = valeur

    @property
    def perimetre(self) -> float:
        return 2 * pi * self._rayon

    @property
    def surface(self) -> float:
        return pi * (self._rayon ** 2)

    # Idée d’approfondissement
    def agrandir(self, pourcentage: float):
    
        facteur = 1 + (pourcentage / 100)
        self.rayon = self._rayon * facteur