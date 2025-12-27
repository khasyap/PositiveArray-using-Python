def positiveArray(N, A):
    n = len(A)
    total = sum(A)
    remainder = total % n

    if remainder == 0:
        return total
    else:
        return total + (n - remainder)


# Input handling
N = int(input())
temp = input().split()

A = []
for i in range(N):
    A.append(int(temp[i]))

print(positiveArray(N, A))
