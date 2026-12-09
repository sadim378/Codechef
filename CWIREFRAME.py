T = int(input())

for i in range(T):
    N, M, X = map(int, input().split())

    perimeter = 2 * (N + M)

    cost = perimeter * X

    print(cost)