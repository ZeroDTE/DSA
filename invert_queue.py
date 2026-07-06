from collections import deque 



def invert_queue(queue) : 


    if len(queue) == 0  :
        return queue
    
    front = queue.popleft() #letztes Element entfernen
    invert_queue(queue) #Umkehren des restlichen Queues
    queue.append(front) #front wieder hinten hinzufügen

    return queue


