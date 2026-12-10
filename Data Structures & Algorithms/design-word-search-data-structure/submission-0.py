class TrieNode():
    def __init__(self):
        self.children = {}
        self.eow = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        
    def addWord(self, word: str) -> None:
        cur = self.root

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        
        cur.eow = True

    def search(self, word: str) -> bool:
        def dfs(root, s):
            # params: parent node and char we're at
            cur = root

            for i in range(s, len(word)):
                c = word[i]
                if c == ".":
                    for child in cur.children.values():
                        if dfs(child, i + 1):
                            return True
                    return False 
                else:
                    # regular lookup
                    if c not in cur.children:
                        return False
                    cur = cur.children[c]
            
            return cur.eow
        
        return dfs(self.root, 0)
                

                    









