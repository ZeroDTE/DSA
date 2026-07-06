def nuggets(n):

    min_packete = float("inf") # wir wollen das minimieren. Start also so hoch wie möglich

    beste_kombination = None 


    max_6 = n // 6 + 1 #  + 1 weger der Range funktion.
    max_9 = n // 9 + 1
    max_20 = n // 20 + 1


    for i in range(max_6): 
        for j in range(max_9) : 
            for k in range(max_20): 

                if (i * 6 + j * 9 + k * 20) == n : 
                    Anzahl_Packete = i + j + k

                    if Anzahl_Packete < min_packete : # wir vergleichen aktuell vs min bisher und überschreiben min mit aktuell falls diese noch kleiner ist 
                        min_packete = Anzahl_Packete

                        beste_kombination = (i,j,k) # Tuple mit (6er,9er,20er) Packete

    if beste_kombination is not None : 
        print(f"{beste_kombination[0]} x 6er {beste_kombination[1]}x 9er{beste_kombination[2]}x 20er")
        return beste_kombination
    
    else : 
        print("Packete nicht gefunden")
        return None