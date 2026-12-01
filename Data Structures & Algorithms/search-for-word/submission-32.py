class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        v = set()
        def dfs(i,j,k):
            if k == len(word):
                return True
            if ((i < 0 or i >= len(board)) or (j < 0 or j >= len(board[0]))):
                return False
            if board[i][j]  !=  word[k] or (i,j) in v:
                return False
            v.add((i,j))
            res = dfs(i-1,j,k+1) or dfs(i+1,j,k+1) or dfs(i,j+1,k+1) or dfs(i,j-1,k+1)
            v.remove((i,j))
            return res
        for i in range(0,len(board)):
            for j in range(0,len(board[i])):
                r = dfs(i,j,0)
                if r :
                    return True
        return False

#  O(m * (4^n)) time and O(n) space, where m is the number of cells in the given board and n is the size of the given word.