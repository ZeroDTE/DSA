"""
Aufgabe 1a)
Das Problem besitzt  überlappende Teilprobleme (overlapping subproblems) und eine optimale Teilstruktur.
(Fn ergibt sich direkt aus den kleineren Werten Fn_1 und Fn_2). Genau für solche Probleme eignet sich Dynamische Programmierung:
Jeder Wert F_k wird nur einmal berechnet und in einer Tabelle gespeichert, sodass wir in späteren Aufrufen ihn einfach nachschlagen statt neu zu berechnen.
Dadurch wird der exponentielle aufwand der naiven Rekursion vermieden.
----------------------
Aufgabe 1c) 
Die Schleife läuft von 2 bis n und führt pro Iteration eine konstante Anzahl an Operationen aus (eine Addition und ein Zuweisen).
Es ergibt sich iene  Laufzeit von O(n) (linear). 
Der Speicherbedarf(nicht gefragt) beträgt aauch  O(n) für die Tabelle.
ich denke wir könnten mit einer  Variante mit zwei rollierenden Variablen den Speicherbedarf auf O(1) reduzieren, die Laufzeit bleibt O(n).
"""
def fib_dp(n) :
    if n <= 1 : 
        return n


    dp = [0] * (n + 1)

    dp[0]  = 0 # fib_dp(0) ist 0
    dp[1] = 1 # fib_dp(1) ist 1

    for i in range(2,n+1) :

        dp[i] = dp[i-1] + dp[i-2]


    return dp[n]

if __name__ == "__main__": 
    print(fib_dp(0),fib_dp(2),fib_dp(5),fib_dp(10))