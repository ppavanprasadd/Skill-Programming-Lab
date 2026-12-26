n = int(input())

for _ in range(n):
    s = ''.join(c.lower() for c in input() if c.isalnum())
    print("Yes" if s == s[::-1] else "No")