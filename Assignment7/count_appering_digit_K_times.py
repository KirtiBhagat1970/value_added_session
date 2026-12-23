n = int(input("Enter number: "))
k = int(input("Enter k: "))

s = str(n)
result = []

for i in range(10):
    count = s.count(str(i))

    if count >= k:
        result.append(i)

print(result)