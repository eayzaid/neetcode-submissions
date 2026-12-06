from collections import deque
class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        stack = deque()
        ans = 0
        n , m = len(grid1) , len(grid1[0]) 
        for idx in range(n) :
            for jdx in range(m) :
                if grid2[idx][jdx] == -1 or grid2[idx][jdx] == 0:
                    continue
                stack.append((idx,jdx))
                valid = True
                while stack :
                    i,j = stack.pop()
                    if i < 0 or i >= n or j < 0 or j >= m :
                        continue
                    if grid2[i][j] == -1 or grid2[i][j] == 0: 
                        continue
                    grid2[i][j] = -1 
                    stack.append((i+1,j))
                    stack.append((i-1,j))
                    stack.append((i,j-1))
                    stack.append((i,j+1))
                    if not grid1[i][j] : 
                        valid = False
                if valid :
                    ans += 1
        return ans