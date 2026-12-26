def analyzeNumber(n: int) -> dict:
    # Write your solution here
    is_even=(n%2==0)

    is_positive=(n>0)
    
    is_prime=True
    if n<=1:
        is_prime=False
    else:
        for i in range(2,n):
            if n%i==0:
                is_prime=False
                break
    
    is_perfect_square=False
    if n>=0:
        root=int(n ** 0.5)
        if root*root ==n:
            is_perfect_square=True

    digit_count=len(str(abs(n)))
    return {"digit_count":digit_count,
            "is_even":is_even,
            "is_perfect_square":is_perfect_square,
            "is_positive":is_positive,
            "is_prime":is_prime
            }

print(analyzeNumber(25))