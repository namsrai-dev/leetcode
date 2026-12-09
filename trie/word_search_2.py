from typing import List


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        for arr in board:
            for i in arr:
                print(i)









board = [
  ["a","b","c","d"],
  ["s","a","a","t"],
  ["a","c","k","e"],
  ["a","c","d","n"]
],

words = ["bat","cat","back","backend","stack"]

sol = Solution()
sol.findWords(board, words)