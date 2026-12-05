class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ROWS, COLS = len(matrix), len(matrix[0])
        rowZero = False

        # find which rows/cols need to be zeroed
        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0 # set top cell in col to 0

                    if r > 0: # set the 
                        matrix[r][0] = 0
                    else:
                        rowZero = True
        
        for r in range(1, ROWS): # marks everything below and right of first row/col
            for c in range(1, COLS):
                if matrix[0][c] == 0 or matrix[r][0] == 0: # set to 0 if the top of c or row is 0-ed out
                    matrix[r][c] = 0
        
        if matrix[0][0] == 0: # mark first col as 0
            for r in range(ROWS):
                matrix[r][0] = 0
        
        if rowZero: # mark first row as 0
            for c in range(COLS):
                matrix[0][c] = 0