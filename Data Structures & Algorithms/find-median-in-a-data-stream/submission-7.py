class MedianFinder:

    def __init__(self):
        self.minheap = []
        self.maxheap = []
        

    def addNum(self, num: int) -> None:
        
            heapq.heappush(self.maxheap,-num)
            if self.maxheap and self.minheap and (-self.maxheap[0]) > self.minheap[0]:
                p = heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap,-p)
            if len(self.maxheap) > len(self.minheap) + 1:
                p = heapq.heappop(self.maxheap)
                heapq.heappush(self.minheap,-p)
            if len(self.minheap) > len(self.maxheap) + 1:
                p = heapq.heappop(self.minheap)
                heapq.heappush(self.maxheap,-p)
      
        

    def findMedian(self) -> float:
        
        if len(self.minheap) > len(self.maxheap):
            return self.minheap[0]
        elif len(self.maxheap) > len(self.minheap):
            return -self.maxheap[0]
        
        return (-self.maxheap[0] + self.minheap[0]) / 2
# O(logn) time for addNum(), O(1) time for findMedian(), and O(n) space, where n is the current number of elements.

        