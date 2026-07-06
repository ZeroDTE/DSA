class Node : 
    def __init__(self, value):
        self.value = value
        self.next = None




class PriorityQueue:

    def __init__(self): 

        self.root = None
        self._count = 0 # Zähler (Anzhal der sortierten Elemente) start damit count o(1) ist


    def insert(self, value): #o(n)

        newNode = Node(value)
        #Leere Liste oder newNode ist das neueste kleinste Element
        if self.root is None or value < self.root.value :
            newNode.next = self.root
            self.root = newNode


        #Liste durchgehen bis nextnode >= value    
        else : 
            current = self.root

            while current.next is not None and current.next.value < value : 

                current = current.next
            newNode.next = current.next
            current.next = newNode

        self._count += 1


    
    def pop(self) : # o(1)

        if self.root is None :
            return None
        
        smallest = self.root
        self.root = self.root.next
        self._count -= 1

        return smallest.value
    
    def count(self) : 
        return self._count
    

 
