from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def backtrack(i, arr):
            if i == len(nums):
                res.append(arr.copy())
                return

            # авахгүй: nums[i]-тэй тэнцүү бүх хувийг алгасна
            j = i + 1
            while j < len(nums) and nums[j] == nums[i]:
                j += 1
            backtrack(j, arr)

            # авна: дараагийн индекс рүү ердийнхөөрөө
            arr.append(nums[i])
            backtrack(i + 1, arr)
            arr.pop()

        backtrack(0, [])
        return res



sol = Solution()
print(sol.subsetsWithDup([1,2,1]))

        