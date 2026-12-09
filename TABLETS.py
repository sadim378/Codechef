T  = int(input())

for i in range(T):
    X, Y = map(int, input().split())

    required = X * 3

    if Y >= required:
        print("YES")
    else:
        print("NO")