from typing import Union

def calculate(a: int, b: int, op: str) -> Union[int, float, str]:
    # Write your solution here
    if op=="+":
        return a+b
    elif op=="-":
        return a-b
    elif op=="*":
        return a*b
    elif op=="/":
        if b==0:
            return "Division by zero"
        return a/b
    elif op=="//":
        if b==0:
            return "Division by zero error"
        return a//b 
    elif op=="%":
        if b==0:
            return ("Division by zero")
        return a%b 
    elif op=="**":
        return a**b
    else:
        return "invalid operation"
    pass
print(calculate)