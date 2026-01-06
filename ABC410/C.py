n, q = map(int, input().split())

a = [i+1 for i in range(n)]
k = 0

for _ in range(q):
    query = input().split()
    if query[0] == "1":
        p = int(query[1]) - 1
        x = int(query[2])
        index = (p + k) % n
        a[index] = x
    elif query[0] == "2":
        p = int(query[1]) - 1
        index = (p + k) % n
        print(a[index])
    elif query[0] == "3":
        i = int(query[1])
        k += i
