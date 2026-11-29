class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        queue = deque()
        directions = [[-1,0], [1,0], [0,-1], [0,1]]

        for r in range(ROWS): # enqueue the gates
            for c in range(COLS):
                if grid[r][c] == 0:
                    queue.append([r,c])
                    visited.add((r,c))
        
        distance = 0

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                grid[r][c] = distance

                for dr, dc in directions:
                    checkR, checkC = dr+r, dc+c

                    if (checkR < 0 or checkR >= ROWS or
                        checkC < 0 or checkC >= COLS or 
                        (checkR, checkC) in visited or
                        grid[checkR][checkC] == -1):
                        continue
                    queue.append([checkR, checkC])
                    visited.add((checkR, checkC))
            distance += 1
