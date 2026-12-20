class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(matrix), len(matrix[0])

        # its called list compreshension the below definition
        # In the output matrix we have the columns are number
        # of rows in input
        # number of OutputColums = [0] * ROWS
        # number of OutputRows = is columns in input matrix

        result = [[0] * ROWS for _ in range(COLS)] # syntax in python

        for r in range(ROWS):
            for c in range(COLS):
                result[c][r] = matrix[r][c] 
                 
        return result