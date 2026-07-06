def insert_sort(arr) : # die Funktion nimmt ein Array als Argument

    for i in range(1, len(arr)) : # Range hier von 1 bis len(arr) - 1
        j = i

        while arr[j-1]> arr[j] and j > 0 : # durch j > 0 verhindern, dass wir ins negative rutshcen
            arr[j - 1], arr[j] = arr[j], arr[j - 1] # hier passiert das Vertauschen
            j -= 1 # nach dem Vertauschen schauen weiter nach Links und vertauschen evtl wieder

    return arr # sortierter Array