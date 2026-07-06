def nuggets(n,nuggets = [6,9,20] ) :
    """
    nuggets (list) : Die Pakete mit den jeweiligen Größen. default ist [6,9,20]
    n (int) : Anzahl der gewünschten Chicken nuggets 
    """

    dp = [n + 1] * (n + 1) # + 1 weil die Index 0 laso NP[0] ist 0 
    dp[0] = 0 # um 0 zu erreichen brauchen wir immer 0 nuggets
    packages = [0] * (n + 1)
    for i in range(1,n+1) : 
        for nugget in nuggets :

            if i - nugget >= 0 :  
                old_min = dp[i]
                dp[i] = min(dp[i], 1 + dp[i-nugget])

                if dp[i] < old_min :
                    packages[i] = nugget
    if dp[n] != (n + 1) :

        config = {p : 0 for p in nuggets}

        rest = n 
        while rest > 0 : 
            config[packages[rest]] +=1
            rest -= packages[rest]

        answer = " ".join([f"{config[p]}x{p}" for p in nuggets])
                
        print(answer)
                    

    return dp[n] if dp[n] != n + 1 else -1


if __name__ == "__main__" : 
    # Teilaufgabe c
    print("Ergebniss für Teilaufgabe c")
    nuggets(24)
    #Ausgabe : Ergebniss für Teilaufgabe c  : 1x6 2x9 0x20
    #---------------------------------------#
    # Teilaufgabe d
    print("Ergebniss für Teilaufgabe d")
    nuggets(24, nuggets=[1,12,22])
    #Ausgabe :Ergebniss für Teilaufgabe d  : 0x1 2x12 0x22