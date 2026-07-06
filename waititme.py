"""
Aufgabe 3 c): Minimale Gesamtwartezeit
Teilaufgabe a)  : Bei n Aufträgen gibt es n! verschiedene Reihenfolgen.
Teilaufgabe b)  : Bearbeitungszeit (A3, A1, A2) lierft das Minimum.Diese sind audsteigend sortierd worden
Verallgemeinert: Man sortiert die Aufträge nach aufsteigender Bearbeitungszeit und bearbeitet den kürzesten Auftrag zuerst.

Teilaufgabe b) siehe code
Teilaufgabe d) entspricht dem Greedy-Muster.Die Laufzeit wird vom Sortieren bestimmt und liegt damit bei O(n log n)
Die Schleife über die Zeiten ist linaer. Also es bleibt bei O(n log n).
"""
def waittime(T):
    times = sorted(T)

    elapsed = 0      # Zeit, bis der aktuelle Auftrag fertig ist
    total_wait = 0   # Summe aller einzelnen Wartezeiten
    for t in times:
        elapsed += t
        total_wait += elapsed

    return total_wait


if __name__ == "__main__":
    T = [5, 10, 3]
    print(waittime(T))
