n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))

if sorted(str(n1)) == sorted(str(n2)):
    print("Anagram")
else:
    print("Not Anagram")