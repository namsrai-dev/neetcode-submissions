class TrieNode:

    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        temp = self.root

        for idx, i in enumerate(word):
            if not i in temp.children:
                temp.children[i] = TrieNode()
            # if idx == len(word) -1:
            #     temp.is_end = True
            temp = temp.children[i]

        temp.is_end = True


    def search(self, word: str) -> bool:
        def dfs(word, j, root):
            # print("word", j, root.children)
            temp = root
            for i in range(j, len(word)):
                c = word[i]

                if c == ".":
                    for child in temp.children.values():
                        if dfs(word, i+1, child):
                            return True
                    return False
                elif c not in temp.children:
                    return False

                temp = temp.children[c]

            # print("loop is ended", temp)
            return temp.is_end

        root = self.root 
        return dfs(word, 0, root)