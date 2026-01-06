n = int(input())
toy = list(map(int, input().split()))
toy.sort(reverse=True)
box = list(map(int, input().split()))
box.sort(reverse=True)

index = n

for i in range(n-1):
    if toy[i] <= box[i]:
        continue
    else:
        x = toy[i]
        index = i
        box.insert(index, x)
        break

if index == n:
    x = toy[-1]
    print(x)
    exit()
    
for i in range(index, n):
    if toy[i] <= box[i]:
        continue
    else:
        x = -1

print(x)