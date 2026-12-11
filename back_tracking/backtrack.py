from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = []
        subset = []

        def backtrack(i):
            # бүх элементийг шийдсэн бол хариунд нэмнэ
            if i == len(nums):
                print("heck is copy", subset.copy())
                results.append(subset.copy())
                return

            print(subset)
            # 1-р сонголт: nums[i]-г авна
            subset.append(nums[i])
            backtrack(i + 1)

            # буцаах (backtrack), 2-р сонголт: nums[i]-г авахгүй
            subset.pop()
            backtrack(i + 1)

        backtrack(0)
        return results


sol = Solution()
print(sol.subsets([1,2,4]))


# 0 -> subset -> [1], 1 -> subset -> [1,2], 2 -> subset -> [1,2,3], 3 -> subset res.append([1,2,3]), 3 -> [1,2]
