class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS, COLS = len(matrix), len(matrix[0])
        output = []
        top, bottom, left, right = 0, ROWS - 1, 0, COLS - 1

        while len(output) < ROWS * COLS:

            for i in range(left,right+1): # top row
                output.append(matrix[top][i])
            top += 1

            for i in range(top, bottom + 1): # right side
                output.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                for i in range(right, left - 1, -1): # bottom row
                    output.append(matrix[bottom][i])
                bottom -= 1

            if left <= right:
                for i in range(bottom, top - 1, - 1): # left side
                    output.append(matrix[i][left])
                left += 1
        return output