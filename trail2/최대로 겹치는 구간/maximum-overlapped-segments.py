n = int(input())
segments = [tuple(map(int, input().split())) for _ in range(n)]

# Please write your code here.

# 음수에 위치한 지점을 양수자리에 올려놓기 위함
OFFSET = 100

grid = [0] * (OFFSET + 100)


for x1,x2 in segments:
    x1 += OFFSET
    x2 += OFFSET

    for i in range(x1,x2):
        grid[i] +=1


print(max(grid))