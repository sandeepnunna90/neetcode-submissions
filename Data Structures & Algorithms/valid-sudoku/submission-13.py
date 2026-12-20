class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        grid = [[set() for _ in range(3)] for _ in range(3)]

        for r in range(len(rows)):
            for c in range(len(cols)):
                val = board[r][c]
                if val == ".":
                    continue
                    
                if val not in rows[r]:
                    rows[r].add(val)
                else:
                    return False
                
                if val not in cols[c]:
                    cols[c].add(val)
                else:
                    return False
                
                if val not in grid[r//3][c//3]:
                    grid[r//3][c//3].add(val)
                else:
                    return False


                # OR
                # # shown up in this row / this column / this box?
                # if (val in rows[r] or val in cols[c] or val in squares[box_key]):
                #     return False  # duplicate found -> invalid board

                # # No conflict -- record this digit as "seen" in all three groups
                # rows[r].add(val)
                # cols[c].add(val)
                # squares[box_key].add(val)
        return True