from heapq import heappush, heappop


class MedianFinder:
    def __init__(self):
        self.low = []  # Меняем знак, чтобы сверху был максимум.
        self.high = []

    def addNum(self, num):
        heappush(self.low, -num)
        heappush(self.high, -heappop(self.low))
        # В нижней половине столько же чисел или на одно больше.
        if len(self.high) > len(self.low):
            heappush(self.low, -heappop(self.high))

    def findMedian(self):
        if not self.low:
            raise ValueError("Поток пуст")
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2


if __name__ == "__main__":
    finder = MedianFinder()
    finder.addNum(5)
    for x in [2, 10, 4]:
        finder.addNum(x)
        print(finder.findMedian())
