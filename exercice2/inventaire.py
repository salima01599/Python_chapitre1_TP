from pathlib import Path
from article import Article
a1 = Article("Python ", "POO en Python", 180.0,100)
a2 = Article("java", "POO en Java", 150.0, 50)    
a3 = Article("ai", "Deep learning", 200.0, 30)

for a in (a1, a2, a3):
    print(a)
    total = sum(a.valeur_stock() for a in (a1, a2, a3))
    print(f"Valeur d’inventaire : {total:.2f} €")
print("Après approvisionnement :")
with a3:
    a3.approvisionner(5)
    print(a3)