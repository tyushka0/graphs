class Solution:
    def numIslands(self, grid):
        if not grid:
            return 0
        n, m = len(grid), len(grid[0])
        seen = [bytearray(m) for _ in range(n)]
        count = 0
        for i in range(n):
            for j in range(m):
                if seen[i][j] or grid[i][j] not in ("1", 1):
                    continue
                count += 1
                stack = [(i, j)]
                seen[i][j] = 1
                # Отмечаем весь остров до продолжения обхода матрицы.
                while stack:
                    x, y = stack.pop()
                    for a, b in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)):
                        if 0 <= a < n and 0 <= b < m:
                            if not seen[a][b] and grid[a][b] in ("1", 1):
                                seen[a][b] = 1
                                stack.append((a, b))
        return count


if __name__ == "__main__":
    grid = ["11000", "11000", "00100", "00011"]
    print(Solution().numIslands(grid))
