from collections import deque



def invert_stack(stack) : 

    aux1 = []
    aux2 = []


    while len(stack) > 0 : 
        aux1.append(stack.pop())


    while len(aux1) > 0 : 
        aux2.append(aux1.pop())

    
    while len(aux2) > 0 : 
        stack.append(aux2.pop())


    return stack

