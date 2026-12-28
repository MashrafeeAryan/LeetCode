class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        U:
        - no of islands
        input grid of 1s and 0s
        
        P:
        I:
        R:
        E:
    
        """
        def dfs(row, col):
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
                return
            if grid[row][col] == "0":
                return 
            
            grid[row][col] = "0"  

            #UP
            dfs(row-1, col)
            #LEFT
            dfs(row, col -1)
            #RGIHT
            dfs(row, col+1)
            #DOWN
            dfs(row+1, col)
    
        islands = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    islands+=1
                    dfs(r, c)

        return islands