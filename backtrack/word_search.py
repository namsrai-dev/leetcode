# Word Search
# Medium
# Topics
# Company Tags
# Hints
# Given a 2-D grid of characters board and a string word, return true if the word is present in the grid, otherwise return false.

# For the word to be present it must be possible to form it with a path in the board with horizontally or vertically neighboring cells. The same cell may not be used more than once in a word.

# Example 1:



# Input: 
# board = [
#   ["A","B","C","D"],
#   ["S","A","A","T"],
#   ["A","C","A","E"]
# ],
# word = "CAT"

# Output: true
# Example 2:



# Input: 
# board = [
#   ["A","B","C","D"],
#   ["S","A","A","T"],
#   ["A","C","A","E"]
# ],
# word = "BAT"

# Output: false
# Constraints:

# 1 <= board.length, board[i].length <= 5
# 1 <= word.length <= 10
# board and word consists of only lowercase and uppercase English letters.
from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()
        rows = len(board)
        cols = len(board[0])
        res = False

        def backtrack(wo, path, r, c):
            nonlocal res

            if len(path) == len(word):
                # print("getting true")
                res = True
                return
            
            if r < 0 or c < 0 or r == rows or c == cols or (r, c) in visited or len(wo) < 1 or board[r][c] != wo[0]:
                return

            print(wo, board[r][c], path)


            visited.add((r, c))
            path.append(board[r][c])
            backtrack(wo[1:], path, r+1, c)
            backtrack(wo[1:], path, r-1, c)
            backtrack(wo[1:], path, r, c+1)
            backtrack(wo[1:], path, r, c-1)

            path.pop()

            visited.remove((r, c))

        for r in range(rows):
            for c in range(cols):
                backtrack(word, [], r, c)


        return res


board = [
  ["A","B","C","D"],
  ["S","A","A","T"],
  ["A","C","A","E"]
]
word = "BAT"
word2 = "BCA"

sol = Solution()
print(sol.exist(board, word))
print(sol.exist(board, word2))