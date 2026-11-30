class QueueEmptyException(Exception):
    pass


class OrderQueue:
    def __init__(self):
        self.heapList = [0]
        self.currentSize = 0

    def percUp(self, i):
        while i > 1:
            parent = i // 2

            if self.heapList[i].distance > self.heapList[parent].distance:
                temp = self.heapList[i]
                self.heapList[i] = self.heapList[parent]
                self.heapList[parent] = temp

            i = parent

    def addOrder(self, teaOrder):
        self.heapList.append(teaOrder)
        self.currentSize += 1
        self.percUp(self.currentSize)

    def maxChild(self, i):
        left = i * 2
        right = i * 2 + 1
        if right > self.currentSize:
            return left
        if self.heapList[left].distance > self.heapList[right].distance:
            return left
        return right

    def percDown(self, i):
        while i * 2 <= self.currentSize:
            mc = self.maxChild(i)
            if self.heapList[i].distance < self.heapList[mc].distance:
                self.heapList[i], self.heapList[mc] = \
                    self.heapList[mc], self.heapList[i]
            i = mc

    def processNextOrder(self):
        if self.currentSize == 0:
            raise QueueEmptyException()
        root = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.heapList.pop()
        self.currentSize -= 1
        self.percDown(1)
        return root.getOrderDescription()
