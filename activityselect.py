# Aufgabe 2a: 
# Greedy-Algorithmus

def activityselect(A):
    # nach Endzeit aufsteigend sortieren
    sorted_acts = sorted(A, key=lambda act: act[1]) #act activitiy

    result = []
    last_end = float("-inf")
    for (start, end) in sorted_acts:
        # Endzeit muss echt kleiner sein als die nächste Startzeit
        if start > last_end:
            result.append((start, end))
            last_end = end

    return result


if __name__ == "__main__":
    A = [(3, 5), (0, 2), (6, 8), (1, 3), (0, 1), (1, 4),
         (4, 5), (4, 6), (7, 8), (2, 3)]
    print(activityselect(A))

"""
Aufgabe 2b)
Ja, die Strategie besitzt die Greedy-Choice-Eigenschaft. Die Strategie wählt immer die Aktivität mit der frühesten Endzeit unter den noch passenden Aktivitäten.
Man kann zeigen, dass es immer eine optimale Lösung gibt, die diese erste Wahl enthält.
Sei a die Aktivität mit der frühesten Endzeit überhaupt und sei O eine beliebige optimale Lösung, in der die Aktivitäten nach Endzeit sortiert sind. 
Ist die erste Aktivität in O bereits a, sind wir fertig. Andernfalls hat die erste Aktivität b in O eine Endzeit, die nicht früher liegt als die von a, 
denn a endet ja am frühesten von allen. Tauscht man b gegen a aus, entsteht keine Überschneidung, weil a nicht später endet als b und b mit dem Rest von O nicht kollidiert ist. 
Die neue Lösung hat genau gleich viele Aktivitäten und ist damit ebenfalls optimal.
Es gibt also stets eine optimale Lösung, die mit der greedy gewählten Aktivität beginnt. Die lokal beste Wahl führt zur global optimalen Lösung, daher gilt die Greedy-Choice-Eigenschaft.
"""