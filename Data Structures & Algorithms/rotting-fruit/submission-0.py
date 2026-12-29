from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows , cols = len(grid) , len(grid[0])
        rotten_apples = deque()
        fresh_count = 0
        minutes = 0
        for row in range(rows):
            for col in range(cols):
                point = grid[row][col]
                if point==2:
                    rotten_apples.append((row , col))
                elif point==1:
                    fresh_count+=1
    

        directions = [(1,0),(-1,0) , (0,1) , (0,-1)]
        #down , up , right , left
        while rotten_apples and fresh_count>0:
            for i in range(len(rotten_apples)):
                r_row , r_col = rotten_apples.popleft()
                for d_row , d_col in directions:
                    row,col = r_row +d_row , r_col+d_col
                    if (rows>row>=0 and cols>col>=0): #inside grid?
                        grid_value = grid[row][col]
                        if grid_value==1:
                            grid[row][col] = 2
                            rotten_apples.append((row,col))
                            fresh_count-=1
            minutes+=1
        
        return minutes if fresh_count==0 else -1




        