def insertAtPosition(arr: list[int], X: int, P: int) -> list[int]:
    n = len(arr)

    if P < 0 or P >= n:
        return arr

    result = [0] * n

    for i in range(P):
        result[i] = arr[i]

    result[P] = X

    for i in range(P, n - 1):
        result[i + 1] = arr[i]

    return result