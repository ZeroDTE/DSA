def count_if_prime_(A):
    if not A: 
        return 0, 0

    # Größte Zahl finden, um zu wissen, wie groß unser Sieb sein muss
    m = max(A) 
    
    
    # Ein Array erstellen, bei dem wir an ANfang annehmen, alle zahlen sind  Primzahlen
    # Index = Zahl (deshalb Länge m + 1, damit m als Index existiert)
    ist_primzahl = [True] * (m + 1)
    
    # 0 und 1 sind keine Primzahlen, also direkt auf False setzen
    if m >= 0: ist_primzahl[0] = False
    if m >= 1: ist_primzahl[1] = False
    
    # Wir müssen nur bis zur Wurzel von m sieben
    limit = int(m ** 0.5)
    for p in range(2, limit + 1):
        if ist_primzahl[p]: # Wenn p noch True ist, ist es eine Primzahl
            # Alle Vielfachen von p auf False setzen (wir starten bei p*p, 
            # da kleinere Vielfache schon von kleineren Primzahlen markiert wurden)
            for i in range(p * p, m + 1, p):
                ist_primzahl[i] = False
                

    
    count = 0
    # schauen für jede Zahl in A einfach im Array nach.
    
    for zahl in A:
        if ist_primzahl[zahl]:
            count += 1
            
    quote = count / len(A)
    
    print(f"Absolute Häufigkeit der Primzahlen: {count}")
    return count, quote

