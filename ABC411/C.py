n, q = map(int, input().split())
query = list(map(int, input().split()))

board = [False for _ in range(n)] # memo: False = White, True = Black
count = 0

for i in range(q):
    a = query[i] - 1
    x = a - 1
    y = a + 1
    left = board[x] if x >= 0 else False
    right = board[y] if y <= n-1 else False
    if board[a]: # Black -> White
        if left and right:
            count += 1
        elif left or right:
            pass
        else:
            count -= 1
        board[a] = False
    else: # White -> Black
        if left and right:
            count -= 1
        elif left or right:
            pass
        else:
            count += 1
        board[a] = True
    
    print(count)
