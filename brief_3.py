import pandas as pd 
lecteurs = pd.read_csv("lecteurs-6b291d7f377c8967712958.csv")
livres = pd.read_csv("livres-6b291d8785b2b100329565.csv")
emprunts = pd.read_csv("emprunts-6b291d67d1d2e364384641.csv")

# # print(lecteurs.head,livres.head,emprunts.head)

# # 1- calculer nombre de lecteurs inscrit
print(len(lecteurs))
# # 2 - Combien d'emprunts ont été réalisés en tout ?
print(len(emprunts))

# #3- Combien d'emprunts chaque lecteur a-t-il réalisés ?
emp = pd.merge(emprunts,lecteurs,left_on="lecteur_id",right_on="id")
emp_1= emp.groupby("nom").size()
print (emp_1)

# #4- Quels lecteurs ont emprunté plus de 3 livres ?

print(emp_1[emp_1 > 3])

# # Pour chaque genre, combien d'exemplaires la médiathèque possède-t-elle au total ?
total = livres.groupby("genre").size()
print (total)

# #  Quelle est la durée moyenne d'un emprunt (en jours), parmi ceux déjà rendus ?
emprunts['date_emprunt'] = pd.to_datetime(emprunts['date_emprunt'])
emprunts['date_retour'] = pd.to_datetime(emprunts['date_retour'])
moyenne_jours = (emprunts['date_retour'] - emprunts['date_emprunt']).dt.days.mean()
print(moyenne_jours)

# Quelle est la durée moyenne d'emprunt, lecteur par lecteur (parmi les emprunts déjà rendus) ?
emp = pd.merge(emprunts,lecteurs,left_on="lecteur_id",right_on="id")
emprunts['date_emprunt'] = pd.to_datetime(emprunts['date_emprunt'])
emprunts['date_retour'] = pd.to_datetime(emprunts['date_retour'])
emp['de'] = (emprunts['date_retour'] - emprunts['date_emprunt']).dt.days.mean()
moyenne_par_lecteur= emp.groupby(emp["nom"])["de"].mean().reset_index()
print(moyenne_par_lecteur)

# Classer les lecteurs du plus actif (le plus d'emprunts) au moins actif.




