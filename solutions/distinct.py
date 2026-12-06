def solution(A):
    N = len(A)

    # Check if the array is empty
    if N == 0:
        return 0

    # Sort the array
    A.sort()

    count = 1

    # Count the distinct elements
    for i in range(1, N):
        if A[i] != A[i - 1]:
            count += 1

    return count