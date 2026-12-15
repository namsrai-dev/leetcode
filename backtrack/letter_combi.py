# Letter Combinations of a Phone Number
# Medium
# Topics
# Company Tags

# Hints
# You are given a string digits made up of digits from 2 through 9 inclusive.

# Each digit (not including 1) is mapped to a set of characters as shown below:

# A digit could represent any one of the characters it maps to.

# Return all possible letter combinations that digits could represent. You may return the answer in any order.

# Phone keypad letter mapping

# Example 1:

# Input: digits = "34"

# Output: ["dg","dh","di","eg","eh","ei","fg","fh","fi"]
# Example 2:

# Input: digits = ""

# Output: []

from typing import List

digit_num = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []

        if not digits:
            return []

        def backtrack(i, s):
            if len(s) == len(digits):
                res.append(s)
                return

            for j in digit_num[digits[i]]:
                backtrack(i+1, s+j)

        backtrack(0, "")

        return res

sol = Solution()
print(sol.letterCombinations("34"))
print(sol.letterCombinations(""))