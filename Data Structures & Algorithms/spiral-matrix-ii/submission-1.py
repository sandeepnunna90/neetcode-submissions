class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        
        # initialize n * n matrix
        matrix = [[0] * n for _ in range(n)]

        left, right, top, bottom = 0, n-1, 0, n-1

        val = 1


        # <= mainly because we have the odd 3 x 3 
        # matrix where they can equal
        while left <= right and top <= bottom: 

            # Fill in every value in the TOP row from left to right
            for i in range(left, right+1):
                matrix[top][i] = val
                val += 1
            top += 1

            # Fill in every value in the RIGHT column from top to bottom
            for i in range(top, bottom+1):
                matrix[i][right] = val
                val += 1
            right -= 1
            
            # Fill in every value in the BOTTOM row from right to left
            for i in range(right, left-1, -1):
                matrix[bottom][i] = val
                val += 1
            bottom -= 1
            
            # Fill in every value in the LEFT column from bottom to top
            for i in range(bottom, top-1, -1):
                matrix[i][left] = val
                val += 1
            left += 1
        
        return matrix



    