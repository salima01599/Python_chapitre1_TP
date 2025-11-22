class CompteurPage:
 total_visites=0
 def __init__(self, url: str):
  self.url=url
  CompteurPage.total_visites+=1

 
 def enregistrer_lecture():
    CompteurPage.visites_par_page+=1
    CompteurPage.total_visites+=1
 
 def afficher_stats(self) -> str:
   return f"Page {self.url} — visites globales : {CompteurPage.total_visites} "
 