def merge_sort(A):
    # temporary intermediate storage
    tmp = [0] * len(A)
    
    # Initiale Kopie von A in tmp. 
    # wichtig daamit wir in der Rekursion zwei ausgefüllte Arrays haben, 
    # die abwechselnd die Rolle von Quelle und Ziel übernehmen koennen.
    for i in range(len(A)):
        tmp[i] = A[i]
        
    _sort(tmp, A, 0, len(A) - 1)


def _sort(src, dst, low, high):
    """
    Rekursive Hilfsfunktion, die den Array teilt und den Rollentausch macht.
    
    Parameter:
    src : Source . DEr Array, aus dem in der aktuellen Rekursionstiefe gelesen wird.
    dst : Destination . Der Array, in den das sortierte Ergebnis geschrieben wird.
    low: Der unterste Index des aktuellen Teil-Arrays.
    high  Der oberste Index des aktuellen Teil-Arrays.
    """
    
    # Basisfall: Wenn das Teil-Array nur noch aus einem Element besteht (oder leer ist),
    # gibt es nichts mehr zu teilen oder zu sortieren.
    if low >= high:
        return
    
    # Mitte berechnen, um das Array in zwei Hälften zu spalten.
    mid = low + (high - low) // 2
    
    # Der eigentliche Trick fuer den In-Place-Charakter: 
    # Beim rekursiven Abstieg tauschen src und dst die Plätze.
    # Also in der Nächste Ebene heisst es so etwas wie : "Nimm mein Ziel (dst) als deine Quelle, 
    # sortiere sie und schreib das Ergebnis in meine aktuelle Quelle (src)".
    _sort(dst, src, low, mid)
    _sort(dst, src, mid + 1, high)
    
    # Nachdem beide Hälften in 'src' sortiert vorliegen, 
    # mergen wir sie jetzt  zusammen und schreiben sie in 'dst'.
    _merge(src, dst, low, mid, high)


def _merge(src, dst, low, mid, high):
    """
    füge zwei bereits sortierte Teilbereiche zu einem sortierten Gesamtbereich.
    
    Parameter:
    src : der Array, in dem die beiden sortierten Haelften aktuell liegen.
    dst : der Array, in den das zusammengefügte Ergebnis geschrieben wird.
    low : Startindex der linken Hälfte.
    mid : Endindex der linken Hälfte.
    high : Endindex der rechten Hälfte.
    """
    
    # i ist der Laufindex für die linke Hälfte (startet bei low)
    i = low
    
    # j ist der Laufindex für die rechte Hälfte (startet bei mid + 1)
    j = mid + 1
    
    # k ist der Laufindex für den Ziel-Array dst
    for k in range(low, high + 1):
        # Wir prüfen zwei Bedingungen, um das naechstkleinere Element auszuwählen:
        # 1. Ist die linke Hälfte noch nicht erschoepft? (i <= mid)
        # 2. Ist die rechte Hälfte schon leer (j > high) ODER 
        #    ist das Element links kleiner/gleich dem Element rechts? (src[i] <= src[j])
        if i <= mid and (j > high or src[i] <= src[j]):
            dst[k] = src[i]
            i += 1
        else:
            # sonst nehmen wir das Element aus der rechten Hälfte
            dst[k] = src[j]
            j += 1