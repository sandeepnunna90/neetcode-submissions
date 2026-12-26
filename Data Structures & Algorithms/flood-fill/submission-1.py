class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        
        original = image[sr][sc]
        if original == color:
            return image

        ROWS, COLS = len(image), len(image[0])
        
        def dfs(image, r, c, visit):
            if (min(r,c) < 0 or r == ROWS or c == COLS or (r,c) in visit):
                return
            else:
                visit.add((r,c))
                if image[r][c] == original:
                    image[r][c] = color
                    dfs(image, r + 1, c, visit)
                    dfs(image, r - 1, c, visit)
                    dfs(image, r, c + 1, visit)
                    dfs(image, r, c - 1, visit)
                return

        dfs(image, sr, sc, set())
        return image