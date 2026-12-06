def solution(A):
    N = len(A)

    # At least three elements are needed
    if N < 3:
        return 0

    # Sort the array in ascending order
    A.sort()

    # Check consecutive groups of three elements
    for i in range(N - 2):
        if A[i] + A[i + 1] > A[i + 2]:
            return 1

    # No valid triangle was found
    return 0