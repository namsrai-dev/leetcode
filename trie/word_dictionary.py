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
            if idx == len(word) -1:
                temp.children[i].is_end = True
            temp = temp.children[i]
            

    def search(self, word: str) -> bool:
        pass
        


wordDictionary = WordDictionary();
wordDictionary.addWord("day");
wordDictionary.addWord("bay");
wordDictionary.addWord("may");
wordDictionary.search("say"); # return false
wordDictionary.search("day"); # return true
wordDictionary.search(".ay"); # return true
wordDictionary.search("b.."); # return true