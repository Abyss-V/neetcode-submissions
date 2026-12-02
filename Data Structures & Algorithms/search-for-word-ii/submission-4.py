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
'''
Time: O(m * n * 4 * 3^(t-1) + s)
Space: O(s)

m = number of rows.
n = number of columns.
t = length of the longest word.
s = sum of the lengths of all words.

Time:
- O(s) for building the Trie.
- O(m * n) for starting DFS from every cell.
- 4 represents the four possible initial directions.
- 3^(t-1) represents the branching into at most three
  unvisited directions at each subsequent step.
- String concatenation is bounded by a constant since t <= 10.
- Converting the result set to a list costs O(k), where k
  is the number of words found. Since k <= s, it is absorbed by O(s).

Space:
- O(s) for storing the Trie.
- O(t) for the visited set, which stores the current path.
- O(t) for the recursion stack.
- O(t²) for strings stored across recursive calls.
- O(k) for the result set and its conversion to a list
  (word characters require at most O(s) additional space).

Since t <= 10 and k <= s:
O(s + t + t² + k) simplifies to O(s).
'''