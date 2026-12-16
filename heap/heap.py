
class MinHeap:

    def __init__(self):
        self.data = []

    def peak(self):
        return self.data[0] if self.data else None

    def push(self, value):
        self.data.append(value)
        self._shift_up(len(self.data) - 1)

    def pop(self):
        if not self.data:
            raise IndexError("Heap хоосон байна")
        smallest = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self._shift_down(0)
        return smallest

    def _shift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i] >= self.data[parent]:
                break
            self.data[i], self.data[parent] = self.data[parent], self.data[i]
            i = parent

    def _shift_down(self, i):
        n = len(self.data)
        while True:
            left, right = 2 * i + 1, 2 * i + 2
            smallest = i
            if left < n and self.data[left] < self.data[smallest]:
                smallest = left
            if right < n and self.data[right] < self.data[smallest]:
                smallest = right
            if smallest == i:
                break                         # хоёр хүүхдээсээ их биш
            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest