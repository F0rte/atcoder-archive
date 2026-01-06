import math

n = int(input())

def max_square(num: int) -> int:
    sqrt = math.sqrt(num)
    return math.floor(sqrt)

def make_result(num: int):
    lst = set()
    tmp_sum = set()
    for i in range(num):
        for j in range(i, num):
            if i == j:
                continue
            else:
                x, y = i + 1, j + 1
                sum = x ** 2 + y ** 2
                if sum in tmp_sum and sum in lst:
                    lst.remove(sum)
                elif sum not in tmp_sum and sum <= n:
                    tmp_sum.add(sum)
                    lst.add(sum)
    return lst

square = max_square(n)
result = make_result(square)

sorted_result = sorted(result)
print(len(sorted_result))
print(" ".join(map(str, sorted_result)))
