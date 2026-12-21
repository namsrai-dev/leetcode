# Task Scheduler
# Medium
# Topics
# Company Tags

# Hints
# You are given an array of CPU tasks tasks, where tasks[i] is an uppercase english character from A to Z. You are also given an integer n.

# Each CPU cycle allows the completion of a single task, and tasks may be completed in any order.

# The only constraint is that identical tasks must be separated by at least n CPU cycles, to cooldown the CPU.

# Return the minimum number of CPU cycles required to complete all tasks.

# Example 1:

# Input: tasks = ["X","X","Y","Y"], n = 2

# Output: 5
# Explanation: A possible sequence is: X -> Y -> idle -> X -> Y.

# Example 2:

# Input: tasks = ["A","A","A","B","C"], n = 3

# Output: 9
# Explanation: A possible sequence is: A -> B -> C -> Idle -> A -> Idle -> Idle -> Idle -> A.

# Constraints:

# 1 <= tasks.length <= 10000
# 0 <= n <= 100


# Topics

# Recommended Time & Space Complexity

# Hint 1

# Hint 2

# Hint 3

# Hint 4

# Company Tags
# Please upgrade to NeetCode Pro to view company tags.

# Seen this question in a real interview?


from collections import Counter, deque
import heapq
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        my_dict = Counter(tasks)
        max_heap = [-cnt for cnt in my_dict.values()]
        heapq.heapify(max_heap)
        queue = deque()
        res = 0

        while queue or max_heap:
            res += 1

            if max_heap:
                popped = heapq.heappop(max_heap)
                if popped < -1:
                    queue.append([popped + 1, res + n])   # ready time, not a countdown
            else:
                res = queue[0][1]                         # skip all idle cycles at once

            if queue and queue[0][1] == res:
                heapq.heappush(max_heap, queue.popleft()[0])

        return res

    
sol = Solution()
print(sol.leastInterval(["X","X","Y","Y"], n = 2))

print(sol.leastInterval(["A","A","A","B","C"], n = 3))


# A -> B -> C -> Idle -> A -> Idle -> Idle -> Idle -> A

# [-3, -1, -1], [] -> [-1, -1], [-2, 3] -> [-1], [-2, 2] -> [], [-2,1] -> [-1], [],

# []