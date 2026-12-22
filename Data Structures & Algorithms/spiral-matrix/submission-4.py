class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        left, right = 0, len(matrix[0])
        top, bottom = 0, len(matrix)

        row, col = 0, 0
        

        

        while left < right and top < bottom:
            # get every value (i) in the top row left To right
            for i in range(left, right):
                result.append(matrix[top][i])
            top += 1

            # get every value (i) in the right most column top To Bottom
            for i in range(top, bottom):
                result.append(matrix[i][right-1])
            right -= 1

            # Mainly for single row matrix like [1, 2, 3]
            # OR Column Matrix  
            # [1,
            #  2, 
            #  3]
            # Run this or iterate it to understand what happens 
            # and why we need the if statment here at this point
            if not (left < right and top < bottom):
                break

            # get every value (i) on the bottom row from right to left
            for i in range(right-1, left-1, -1):
                result.append(matrix[bottom-1][i])
            bottom -= 1

            # get every value (i) on the left column from bottom to top:
            for i in range(bottom-1, top-1, -1):
                result.append(matrix[i][left])
            left += 1

        return result

            







        
        