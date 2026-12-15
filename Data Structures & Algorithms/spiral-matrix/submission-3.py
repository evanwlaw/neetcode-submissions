class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)
        output = []

        while len(output) < len(matrix) * len(matrix[0]):
            # top
            for i in range(left, right):
                output.append(matrix[top][i])
            top += 1

            # right
            for i in range(top, bottom):
                output.append(matrix[i][right - 1])
            right -= 1

            # bottom
            if top < bottom:
                for i in range(right - 1, left - 1, -1):
                    output.append(matrix[bottom - 1][i])
                bottom -= 1
            
            # left
            if left < right:
                for i in range(bottom - 1, top - 1, -1):
                    output.append(matrix[i][left])
                left += 1
        return output