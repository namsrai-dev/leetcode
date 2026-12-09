from typing import List


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows = len(board)
        cols = len(board[0])
        visited = set()
        res = []

        def dfs(r, c, path):
            if r < 0 or c < 0 or rows <= r or cols <= c or (r, c) in visited:
                return

            visited.add((r, c))
            path.append(board[r][c])
            res.append("".join(path))
            print("where visited is", visited)
            print("where path is", path)

            dfs(r + 1, c, path)
            dfs(r - 1, c, path)
            dfs(r, c + 1, path)
            dfs(r, c - 1, path)

            path.pop()
            visited.remove((r, c))
            # print("able to move", r, c)

        for r in range(len(board)):
            for c in range(len(board[r])):
                print("started from --- ", board[r][c])
                dfs(r, c, [])

        return res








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
print(sol.findWords(board2, words))