# Aufgabe 1: l
# Backtracking-Algorithmus

def game(P, v):
    n = len(P)

    def backtrack(index, remaining, selected):
        # remaining ist der Betrag, der noch erreicht werden muss
        if remaining == 0:
            # passende Teilmenge gefunden
            return list(selected)
        if index == n or remaining < 0:
            # kein Artikel mehr oder Budget bereits überschritten
            return None

        # aktuellen Artikel mitnehmen
        selected.append(P[index])
        result = backtrack(index + 1, remaining - P[index], selected)
        if result is not None:
            return result

        # Backtracking und ohne den Artikel weitersuchen
        selected.pop()
        return backtrack(index + 1, remaining, selected)

    solution = backtrack(0, v, [])
    if solution is None:
        return []
    return solution


if __name__ == "__main__":
    p = [8, 7, 5, 10, 9]
    print(game(p, 15))
    print(game(p, 11))
