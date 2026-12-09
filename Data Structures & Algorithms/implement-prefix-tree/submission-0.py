class TrieNode:
    def __init__(self):
        self.children = {}
        self.eow = False


class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # need to iterate through an existing word or create a new word
        cur = self.root
        # start at the root

        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
                # if not in list you want to create a new node
            cur = cur.children[c]
        
        cur.eow = True

    def search(self, word: str) -> bool:
        cur = self.root
        # start at the top of tree
        for c in word:
            if c in cur.children:
                cur = cur.children[c]
            else:
                return False
            # this just breaks early if theres no match
        
        return cur.eow
        
    def startsWith(self, prefix: str) -> bool:
        cur = self.root

        for c in prefix:
            if c in cur.children:
                cur = cur.children[c]
            else:
                return False

        return True
        
        