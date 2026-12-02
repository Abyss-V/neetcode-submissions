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
        


    def search(self, word: str) -> bool:
        curr = self.currNode
        found = False
        def dfs(curr,i):
            nonlocal found
            if i == len(word):
                found = curr.end
                return curr.end
            if word[i]!="." and word[i] not in curr.children:
                return False
            if word[i] != '.':
                dfs(curr.children[word[i]],i+1)
            else:
                for k in curr.children:
                    dfs(curr.children[k],i+1)
            return curr.end
        
       
        dfs(curr,0)
        return found
 
class WordDictionary:

    def __init__(self):
        self.prefixTree = PrefixTree()

    def addWord(self, word: str) -> None:
        self.prefixTree.insert(word)

    def search(self, word: str) -> bool:
        return self.prefixTree.search(word)
