n = int(input())

X = 0
Y = 0
d = 0

for i in range(n):
    x, y = map(int, input().split())
    d += ((x-X)**2 + (y-Y)**2)**(1/2)
    X = x
    Y = y

d += (X**2 + Y**2)**(1/2)

print(d)
