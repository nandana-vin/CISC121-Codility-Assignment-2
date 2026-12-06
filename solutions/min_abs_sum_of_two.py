def solution(A):
    N = len(A)

    
    A.sort()

    left = 0
    right = N - 1
    min_sum = float('inf')

    
    while left <= right:
        current_sum = A[left] + A[right]

        min_sum = min(min_sum, abs(current_sum))

        
        if current_sum == 0:
            return 0

        elif current_sum < 0:
            left += 1

        else:
            right -= 1

    return min_sum