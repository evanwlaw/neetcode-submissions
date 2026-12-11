class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        ROWS, COLS = len(matrix), len(matrix[0])
        top, bottom, left, right = 0, ROWS - 1, 0, COLS - 1

        output = []
        while len(output) < ROWS * COLS:
            # top
            for i in range(left, right + 1):
                output.append(matrix[top][i])
            top += 1

            # right
            for i in range(top, bottom + 1):
                output.append(matrix[i][right])
            right -= 1

            # bottom
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    output.append(matrix[bottom][i])
                bottom -= 1
            # up
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    output.append(matrix[i][left])
                left += 1
        return output