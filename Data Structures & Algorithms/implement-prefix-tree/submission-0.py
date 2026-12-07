class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        temp = self.root
        for idx, i in enumerate(word):
            if not i in temp.children:
                temp.children[i] = TrieNode()
            if idx == len(word) - 1:
                temp.is_end = True
            
            temp = temp.children[i]



    def search(self, word: str) -> bool:
        temp = self.root

        for idx, i in enumerate(word):
            if not i in temp.children:
                return False
            if idx == len(word) - 1 and not temp.is_end:
                return False

            temp = temp.children[i]

        return True

        
    def startsWith(self, word: str) -> bool:
        temp = self.root

        for idx, i in enumerate(word):
            if not i in temp.children:
                return False

            temp = temp.children[i]

        return True