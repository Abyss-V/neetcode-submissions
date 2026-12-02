class Node:
    def __init__(self):
        self.children = {}
        self.end = False
class PrefixTree:

    def __init__(self):
        self.currNode = Node()
        

    def insert(self, word: str) -> None:
        curr = self.currNode
        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
        
            curr = curr.children[c]
        curr.end = True
        


    
class Solution:
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = PrefixTree()
        v = set()
        res = set()
        for w in words:
            trie.insert(w)
        def dfs(i,j,curr,word):
            
            if ((i < 0 or i >= len(board)) or (j < 0 or j >= len(board[0]))):
                return 
            if board[i][j] not in curr.children or (i,j) in v:
                return 
            v.add((i,j))
            curr = curr.children[board[i][j]]
            word += board[i][j]
            if curr.end:
                res.add(word)
            dfs(i-1,j,curr,word) 
            dfs(i+1,j,curr,word) 
            dfs(i,j+1,curr,word) 
            dfs(i,j-1,curr,word)
            v.remove((i,j))
        root = trie.currNode
        for i in range(0,len(board)):
            for j in range(0,len(board[i])):
                dfs(i,j,root,"")
    
        return list(res)