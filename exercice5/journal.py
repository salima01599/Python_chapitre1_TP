from datetime import datetime

class JournalTaches:
    def __init__(self, nom_fichier: str = "journal.txt"):
        self.nom_fichier = nom_fichier
        self._fichier = None


    def __enter__(self):
        self._fichier = open(self.nom_fichier, "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        if self._fichier is None:
            raise RuntimeError("Le fichier n'est pas ouvert.")
        timestamp = datetime.now().isoformat()
        self._fichier.write(f"{timestamp} - {tache}\n")
        self._fichier.flush()  # garantit que l'écriture est immédiate

    
    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._fichier:
            self._fichier.close()
            self._fichier = None

    
    def lire(self):
        with open(self.nom_fichier, "r", encoding="utf-8") as f:
            lignes = f.readlines()
        for ligne in reversed(lignes):
            print(ligne.strip())
