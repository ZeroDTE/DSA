def naive ( names ):

    # for name in names : #iteruere über die Namen in der Liste Names
    #     count = 0 # ein Zähler für Anzahl der Male pro Name
    #     for other in names : 
    #         if name == other : # für jeden Name itereieren nochmal die Liste durch. Wenn sich der Name wiederholt wird count um 1 erhöht
    #             count += 1

    #     if count > len(names) / 2 : #wenn count groeßer ist als die Hälfte der Listenlängen, dann haben wir einen Wahlsieger
    #         return name
   
        
    # nobody wird ausgegeben wenn die letzte if bedingung nicht erfüllt ist.

    return "nobody"


import unittest

class TestNaive(unittest.TestCase):
    def test_no_winner(self):
        self.assertEqual(naive(["B", "C", "A", "A"]), "nobody")

    def test_winner_last(self):
        self.assertEqual(naive(["B", "C", "A", "A", "A"]), "A")

    def test_winner_first(self):
        self.assertEqual(naive(["B", "B", "B", "A", "A"]), "B")

unittest.main()