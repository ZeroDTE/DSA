def smart( names ) : 
    # phase 1 :  wir wollen den Kandidaten rausfinden 
    candidate = None 
    counter =  0

    for name in names : 
        # Wenn der Zähler bei 0 ist, gibt es keinen aktuellen Kandidaten.Der aktuelle Name wird zum neuen Kandidaten.
        if counter == 0 : 
            candidate = name 
            counter += 1
        elif name == candidate : #Der aktuelle Name stimmt mit dem Kandidaten überein.d.h eine Stimme mehr für diesen Kandidaten
            counter +=1 
        else : 
            counter -= 1  #Der aktuelle Name ist anders als der Kandidat.Diese Stimme "löscht" die Stimme des Kandidaten aus

    # phase 2 :  wir wollen den Kandidaten verfizieren

    count = 0 
    for name in names : 
        if name == candidate : 
            count +=1 

    if count > len(names) / 2 : 
        return candidate 

    return "nobody"

import unittest

class TestNaive(unittest.TestCase):
    def test_no_winner(self):
        self.assertEqual(smart(["B", "C", "A", "A"]), "nobody")

    def test_winner_last(self):
        self.assertEqual(smart(["B", "C", "A", "A", "A"]), "A")

    def test_winner_first(self):
        self.assertEqual(smart(["B", "B", "B", "A", "A"]), "B")

unittest.main(argv=[''], exit=False)
        
            