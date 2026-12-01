T = int(input())

for i in range(T):
    X, Y, Z = map(int, input().split())

    population = X - Y + Z

    print(population)