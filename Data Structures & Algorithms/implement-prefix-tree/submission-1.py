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
        for c in word:
            if c not in curr.children:
                return False
            else:
                curr = curr.children[c]
   
        return curr.end
    def startsWith(self, prefix: str) -> bool:

        curr = self.currNode
        for c in prefix:
            if c not in curr.children:
                return False
            curr = curr.children[c]
    
        return True
        
# time:O(n) where n is the length of string;space:O(t) t is number of nodes