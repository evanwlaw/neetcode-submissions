from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        0       1       2      3

        inf    -1       0       inf
        inf     inf     inf      -1
        inf     -1      inf     -1
        0       -1      inf     inf

        bfs from cells that are 0
        """
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[-1,0], [1,0], [0,-1], [0,1]]
        queue = deque() # r,c,dist
        visited = set()

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append([r,c,0])
                    visited.add((r,c))

        while queue:
            for _ in range(len(queue)):
                r, c, dist = queue.popleft()

                for dr, dc in directions:
                    nR, nC = dr+r, dc+c

                    if (nR < 0 or nR >= ROWS or
                        nC < 0 or nC >= COLS or
                        (nR,nC) in visited or 
                        grid[nR][nC] == -1):
                        continue
                    queue.append([nR, nC, dist+1])
                    visited.add((nR,nC))
                    grid[nR][nC] = dist + 1


