import time

def find_best_way(m, n, grid: list[list[int]]):
    ways: list[list[int]] = []

    def find_paths(i, j, path):
        path.append(grid[i][j])

        if i == m - 1 and j == n - 1:
            ways.append(path.copy())

        else:
            if i + 1 < m:
                find_paths(i + 1, j, path)

            if j + 1 < n:
                find_paths(i, j + 1, path)

        path.pop()

    find_paths(0,0,[])

    sum_val = 0
    smallest_val = 0
    wres_index = 0
    i_index = 0

    for i in ways:
        for j in i:
            sum_val += j

        if ways[0] == i:
            smallest_val = sum_val
        else:
            if sum_val < smallest_val:
                smallest_val = sum_val
                wres_index = i_index
        sum_val = 0
        i_index += 1

    res = (smallest_val, ways[wres_index])
    

    
    return res

def dp_best_way(m: int, n: int, grid: list[list[int]]):
    dp = [[0] * n for _ in range(m)]

    dp[0][0] = grid[0][0]

    # First row
    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + grid[0][j]

    # First column
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + grid[i][0]

    # Remaining houses
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = grid[i][j] + min(
                dp[i-1][j],
                dp[i][j-1]
            )

    return dp[m-1][n-1]

while True:
    inp1 = input("")
    [m, n] = inp1.split(" ")

    if inp1 == "exit":
        break

    values = []
    for i in range(0,int(m)):
        inp2 = input("")
        if len(inp2.split(" ")) != int(n):
            raise ValueError("Number values does not equal to number of rows entered")

        k = []
        for j in inp2.split(" "):
            k.append(int(j))
        values.append(k)


    s_time = time.time()

    # Answer with counting all pathes (impractical for large m and n):

    # r = find_best_way(int(m), int(n), values)
    # print(f"\nSum of values for best route: {r[0]}")
    # print(f"Best route: {r[1]}\n")
    # print(f"Took {time.time() - s_time}s to complete.")

    # Takes 82 seconds for a 15*15 matrix of values


    # Answer with dynamic programming (less time but without knowing the exact path it took):

    dpr = dp_best_way(int(m), int(n), values)

    print(f"\nSum of values for best route: {dpr}")
    print(f"Took {time.time() - s_time}s to complete.")

    # Takes 0.0005 seconds for a 15*15 matrix of values