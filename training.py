import pandas as pd 

eleves = pd.DataFrame({
    "id" : [1,2,3],
    "nom" : ["Alice","bob","Chloe"]
})

notes = pd.DataFrame({
    
    "eleve_id" : [1,1,2,3,3,3],
    "matiere"  : ["Maths","Français","Maths","Maths","Français","SVT"],
    "note"  : [15,12,8,18,14,10],
    "date_examen" : ["2026-01-07","2026-01-15","2026-01-10","2026-02-01","2026-02-05","2026-02-10"],
    "date_correction" : ["2026-01-17","2026-01-20",None, "2026-02-05","2026-02-09","2026-02-10"],
    
})

# afficher et compter le nombre eleve/notes equivau count
print (len(eleves))
print(len(notes))

# compter le nombre d'entrée de la colonne matiére

print(len(notes["matiere"]))

# trouver la différene du type entre : print(len(notes)) et print(len(notes["notes"]))
print(type(notes), type(notes["note"]))

# afficher moi juste les notes > 12

print(notes[notes["note"]>12])

# equiv join : afficher les notes et le nom de l'eleve a coté
resultat = pd.merge(notes , eleves,left_on="eleve_id",right_on="id")
print(resultat[["nom","matiere","note"]])

# equivau group by + count : combien de notes chaque eleves a t'il 

resultat = pd.merge(notes , eleves,left_on="eleve_id",right_on="id")
name = resultat.groupby("nom").size()
print(name)

# calculer la moyenne par eleve 

resultat = pd.merge(notes , eleves,left_on="eleve_id",right_on="id")
name = resultat.groupby("nom")["note"].mean()
print(name)

# having = calculer quels eleves ont eu plus de 12 de moyenne
print(name[name > 12])

# order by = classer les eleves du meilleur au moins bon
classement = name.sort_values(ascending=False)
print(classement)
