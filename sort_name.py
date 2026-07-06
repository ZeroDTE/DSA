def sort_names(names):
    # 1. Nach Vornamen sortieren
    names.sort(key=lambda name: name[0])
    
    # 2. Nach Nachnamen sortieren. Da .sort() stabil ist (Timsort), 
    # bleibt die Vornamen-Sortierung bei gleichen Nachnamen erhalten.
    names.sort(key=lambda name: name[1])
    return names

# Test mit dem Beispiel
namensliste = [("Max", "Schnell"), ("Max", "Muster"), ("Dora", "Muster"), 
               ("Anna", "Schnell"), ("Tom", "Schnell"), ("Dora", "Schnell")]
print(sort_names(namensliste))

#Ausgabe : [('Dora', 'Muster'), ('Max', 'Muster'), ('Anna', 'Schnell'), ('Dora', 'Schnell'), ('Max', 'Schnell'), ('Tom', 'Schnell')]