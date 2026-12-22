class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        
        # initialize n * n matrix
        matrix = [[0] * n for _ in range(n)]

        left, right, top, bottom = 0, n, 0, n

        val = 1


        # < because right and bottom are exclusive (one past the
        # last column/row), so left == right means nothing is left.
        # In the odd 3 x 3 matrix, the center is still filled:
        # left = 1, right = 2 (same for top and bottom)
        while left < right and top < bottom:

            # Fill in every value in the TOP row from left to right
            for c in range(left, right):
                matrix[top][c] = val
                val += 1
            top += 1

            # Fill in every value in the RIGHT column from top to bottom
            for r in range(top, bottom):
                matrix[r][right-1] = val
                val += 1
            right -= 1
            
            # Fill in every value in the BOTTOM row from right to left
            for c in range(right-1, left-1, -1):
                matrix[bottom-1][c] = val
                val += 1
            bottom -= 1
            
            # Fill in every value in the LEFT column from bottom to top
            for r in range(bottom-1, top-1, -1):
                matrix[r][left] = val
                val += 1
            left += 1
        
        return matrix