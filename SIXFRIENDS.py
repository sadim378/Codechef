T = int(input())

for i in range(T):
    X, Y = map(int, input().split())

    double_cost = 3 * X
    triple_cost = 2 * Y

    if double_cost < triple_cost:
        print(double_cost)
    else:
        print(triple_cost)