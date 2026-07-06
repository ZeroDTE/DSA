def kadane_indices(A):
    max_ges = A[0]
    max_hier = A[0]
    start = 0
    ende = 0
    temp_start = 0

    for i in range(1, len(A)):
        if A[i] > max_hier + A[i]:
            max_hier = A[i]
            temp_start = i
        else:
            max_hier += A[i]

        if max_hier > max_ges:
            max_ges = max_hier
            start = temp_start
            ende = i

    return (max_ges, start, ende)