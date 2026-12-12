class MinStack:

    def __init__(self):
        self.stack = []
        self.heap = []
        self.popped = {}


    def push(self, val: int) -> None:
        self.stack.append(val)
        heapq.heappush(self.heap, val)

    def pop(self) -> None:
        i = self.stack.pop()
        if self.popped.get(i) is None:
            self.popped[i] = 1
        else:
            self.popped[i] += 1

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        res = self.heap[0]
        while self.popped.get(res) is not None:
            heapq.heappop(self.heap)
            if self.popped[res] == 1:
                self.popped[res] = None
            else:
                self.popped[res] -= 1
            res = self.heap[0]
        return res