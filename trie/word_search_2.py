from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Solution:

    def __init__(self):
        self.root = TrieNode()

    def IsWordContained(self, word):
        temp = self.root
        for i in word:
            if not i in temp.children:
                return False
            temp = temp.children[i]

        return True


    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        # res = []

        def dfs(r, c, path, root):
            if r < 0 or c < 0 or rows <= r or cols <= c or (r, c) in visited:
                return

            visited.add((r, c))
            path.append(board[r][c])

            char = board[r][c]

            if char not in root.children:
                root.children[char] = TrieNode()

            # res.append("".join(path))
            # print("where visited is", visited)
            # print("where path is", path)

            dfs(r + 1, c, path, root.children[char])
            dfs(r - 1, c, path, root.children[char])
            dfs(r, c + 1, path, root.children[char])
            dfs(r, c - 1, path, root.children[char])

            path.pop()
            visited.remove((r, c))
            # print("able to move", r, c)

        for r in range(len(board)):
            for c in range(len(board[r])):
                # print("started from --- ", board[r][c])
                dfs(r, c, [], self.root)


        results = []

        for word in words:
            if self.IsWordContained(word):
                results.append(word)

        return results






board = [
  ["a","b","c","d"],
  ["s","a","a","t"],
  ["a","c","k","e"],
  ["a","c","d","n"]
]

board1 = [
  ["a","b","c"],
  ["d","e","f"],
  ["g","h","i"],
]

board2 = [
    ["a","b"],
    ["c","d"],
]

words = ["bat","cat","back","backend","stack"]

sol = Solution()
print(sol.findWords(board, words))