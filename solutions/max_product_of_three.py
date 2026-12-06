def solution(A):
    N = len(A)

    
    A.sort()

    
    product1 = A[N-1] * A[N-2] * A[N-3]

    
    product2 = A[0] * A[1] * A[N-1]

    
    result = max(product1, product2)

    return result