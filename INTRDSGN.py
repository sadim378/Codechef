T = int(input())

for i in range(T):
    X1, Y1, X2, Y2 = map(int, input().split())

    cost1 = X1 + Y1
    cost2 = X2 + Y2

    if cost1 < cost2:
        print(cost1)
    else:
        print(cost2)

