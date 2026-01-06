def get_array(lst):
    ans = []
    for v in lst:
        value = ""
        for i in range(N):
            value += v[i]
        ans.append(value)
    for i in range(N):
        print(ans[i])

def replace(lst, i):
    result_list = [[""] * N for _ in range(N)]
    for x in range(i, N-i+2):
        for y in range(i, N-i+2):
            result_list[y-1][N-x] = lst[x-1][y-1]
    for k in range(N):
        for l in range(N):
            if result_list[k][l] == "":
                result_list[k][l] = lst[k][l]
    # print(i)
    # get_array(result_list)
    return result_list


N = int(input())
array = []
for i in range(N):
    row = []
    s = input()
    for i in s:
        row.append(i)
    array.append(row)
    
# print("debug")
for i in range(1, int(N/2) + 1):
    replaced_array = replace(array, i)
    array = replaced_array

# print("answer")
get_array(array)
