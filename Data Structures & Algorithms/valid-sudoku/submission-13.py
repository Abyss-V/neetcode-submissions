class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col_v = defaultdict(set)
        for i,row in enumerate(board):
            
            row_v = set()
            for j,col in enumerate(row):
                if col in row_v:
                    return False
                if col in col_v[j]:
                    return False
                if board[i][j].isdigit():
                    col_v[j].add(board[i][j])
                    row_v.add(board[i][j])
        
        i = 0
        j = 0
        while i < 9:
            while j < 9:
                k = 0
                box_v = set()
                while k < 3:
                    l = 0
                    while l < 3:
                        if board[i+k][j+l].isdigit():
                            if board[i+k][j+l] in box_v:
                                return False
                            else:
                                box_v.add(board[i+k][j+l])
                        l+=1
                    k+=1
                j += 3
            i += 3
        return True