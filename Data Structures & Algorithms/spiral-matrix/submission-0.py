class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix:
            return []
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bottom, left, right = 0, ROWS - 1, 0, COLS - 1
        output = []

        while len(output) < ROWS * COLS:
            for i in range(left, right + 1): # top
                output.append(matrix[top][i])
            top += 1

            for i in range(top, bottom + 1): # right
                output.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for i in range(right, left - 1, -1): # bottom, go backwards
                    output.append(matrix[bottom][i])
                bottom -= 1
            
            if left <= right:
                for i in range(bottom, top - 1, -1): # left, go upwards
                    output.append(matrix[i][left])
                left += 1
        return output