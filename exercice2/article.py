from pathlib import Path

class Article:
    
    def __init__(self, reference: str, designation: str, prix_ht: float, stock: int):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock
        self.handle = None   # initialisé à None
    
    def valeur_stock(self) -> float:
        return self.prix_ht * self.stock
    
    def __str__(self):
        return f"Réf {self.reference} — {self.designation} : {self.stock} unités à {self.prix_ht} € HT"
    
    def __enter__(self):
 
        self.handle = open("mouvements.log", "a", encoding="utf-8")
        return self  
    
    def __exit__(self, exc_type, exc, tb):
        if self.handle:
            self.handle.close()
    
    def approvisionner(self, qte: int):
        self.stock += qte

        
        if self.handle:
            self.handle.write(
                f"Approvisionnement : +{qte} unités — "
                f"{self.reference} ({self.designation}) → stock : {self.stock}\n"
            )
        else:
           
            with open("mouvements.log", "a", encoding="utf-8") as f:
                f.write(
                    f"Approvisionnement : +{qte} unités — "
                    f"{self.reference} ({self.designation}) → stock : {self.stock}\n"
                )
