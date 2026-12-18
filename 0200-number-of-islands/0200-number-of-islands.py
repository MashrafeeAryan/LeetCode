class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        U: to find the number of islands
        Input= grid with 1s and 0s
        where 0 is water and 1 is land
        an island is only considered island if it is surounded by 0s
        gird noundary can also border an island and the grid boundary is water
        P:
        1. recursion(row, col):
        2. if row <0 or row>= len(grid) or col < 0 or col>= len(grid[0])
        if gird[row][col] == "0":
            return
        
        number_of_islands+=1

        grid[row][col] = "0"

        # up
        recursion(row -1, col)
        #down
        recursion(row  + 1, col)
        #left
        recursion(row, col-1)
        #right
        recursion(row, col+1)

        """

        number_of_islands = 0
        def recursion(row, col):
            if row <0 or row>= len(grid) or col < 0 or col>= len(grid[0]):
                return
            if grid[row][col] == "0":
                return
            

            grid[row][col] = "0"

            # up
            recursion(row -1, col)
            #down
            recursion(row  + 1, col)
            #left
            recursion(row, col-1)
            #right
            recursion(row, col+1)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if  grid[row][col] == "1":
                    number_of_islands+=1
                    recursion(row, col)
        
        return number_of_islands
        