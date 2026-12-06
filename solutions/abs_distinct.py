def solution(A):
    
    S = set()

    for element in A:
        value = abs(element)
        S.add(value)

    
    return len(S)