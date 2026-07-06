# Dictionary als Cache (Memoization) zur Vermeidung redundanter Berechnungen
memo = {0: 0, 1: 1, 2: 1}

def fibonacci2(n):
    if n in memo:
        return memo[n]
    
    if n % 2 != 0:
        # ungerade Zahlen n mit k = (n+1)/2
        k = (n + 1) // 2
        res = fibonacci2(k)**2 + fibonacci2(k - 1)**2
    else:
        # gerade Zahlen n mit k = n/2
        k = n // 2
        res = fibonacci2(k)**2 + 2 * fibonacci2(k) * fibonacci2(k - 1)
        
    memo[n] = res
    return res