class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        """
        Input: three integers sr, sc, color.
        (sr, sc) is the starting pixel
        1. convert the tsarting pixel to color
        2. any pixel that shares a side with [sr, sc] 
        up, down,left, change to color only if it has same as the starting color
        3. probably we dont have adjacents pixels or anoher scenrios
        original_color = image[sr][sc]
        1. recursion(row, col):
        2. if row < 0 or row >= len(image) or col < 0 or col >= len(image[0]):
            return 
        if image[row][col] != original_color:
            return
        
        image[row][col] = color

        #up
        recursion(row-1, col)
        recursion(row+1, col)
        recurion(row, col+1)
        recurion(row, col-1)

        

        """
        original_color = image[sr][sc]
        def recursion(row, col):
            if row < 0 or row >= len(image) or col < 0 or col >= len(image[0]):
                return 
            if image[row][col] != original_color:
                return
            
            image[row][col] = color

            #up
            recursion(row-1, col)
            recursion(row+1, col)
            recursion(row, col+1)
            recursion(row, col-1)

        if original_color == color:
            return image
        recursion(sr, sc)
        return image            
            
