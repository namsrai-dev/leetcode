import heapq


class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        

    def addNum(self, num: int) -> None:
        if len(self.max_heap) == len(self.min_heap):
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)

        if self.min_heap and self.max_heap:
            print(self.min_heap, self.max_heap)
            if self.min_heap[0] < -self.max_heap[0]:
                print("swapping")
                popped_min = heapq.heappop(self.min_heap)
                popped_max = -heapq.heappop(self.max_heap)
                heapq.heappush(self.min_heap, popped_max)
                heapq.heappush(self.max_heap, -popped_min)

        print(self.min_heap, self.max_heap)

    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else: 
            return (self.min_heap[0] + -self.max_heap[0]) / 2


sol = MedianFinder()
# sol.addNum(1)
# sol.addNum(2)
# sol.addNum(3)
# sol.addNum(4)
# sol.addNum(5)
# sol.addNum(6)
# sol.addNum(7)
# print(sol.findMedian())
sol.addNum(7)
sol.addNum(6)
sol.addNum(5)
sol.addNum(4)
sol.addNum(3)
sol.addNum(2)
print(sol.findMedian())
# min = [5,6,7]  max = [-4,-3,-2,-1]

# 1 -> min = [] max = [1]
# 2 -> min = [2] max = [1]