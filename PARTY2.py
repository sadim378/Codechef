T = int(input())

for i in range(T):
    N, X, K = map(int, input().split())

    total = N * X

    if K >= total:
        print("YES")
    else:
        print("NO")