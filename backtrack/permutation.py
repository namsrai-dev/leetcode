from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(arr):

            if len(arr) == len(nums):
                res.append(arr.copy())
                return

            for i in range(len(nums)):
                if nums[i] not in arr:
                    arr.append(nums[i])
                    backtrack(arr)
                    arr.pop()


        backtrack([])


        return res


sol = Solution()
print(sol.permute([1,2,3]))