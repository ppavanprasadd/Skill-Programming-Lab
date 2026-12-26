# Second Largest Element

n = int(input())

arr = []

for i in range(n):
    arr.append(int(input()))

unique = list(set(arr))
unique.sort()

if len(unique) < 2:
    print(-1)
else:
    print(unique[-2])