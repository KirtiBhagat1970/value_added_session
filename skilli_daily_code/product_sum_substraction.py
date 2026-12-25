def subtractProductAndSum(n: int) -> int:
    # Write your solution here
    if n==0:
        return 0
    sum=0
    product=1
    while n>0:
        rem=n%10
        sum=sum+rem
        product=product*rem
        n=n//10
    
    result=product-sum
    print(result)
subtractProductAndSum(1234)