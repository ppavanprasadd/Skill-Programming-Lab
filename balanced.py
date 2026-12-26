# Balanced Parentheses

s = input()

stack = []
pairs = {')': '(', '}': '{', ']': '['}

for ch in s:
    if ch in '({[':
        stack.append(ch)

    elif ch in ')}]':
        if not stack or stack[-1] != pairs[ch]:
            print("Not Balanced")
            break
        stack.pop()

else:
    if not stack:
        print("Balanced")
    else:
        print("Not Balanced")