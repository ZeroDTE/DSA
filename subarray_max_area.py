def subarray_max_area(A):
    max_val = A[0]
    idx = 0
    for i in range(1, len(A)):
        if A[i] > max_val:
            max_val = A[i]
            idx = i
    return (max_val, idx, idx)