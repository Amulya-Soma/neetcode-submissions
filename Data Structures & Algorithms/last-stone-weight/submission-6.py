class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for i in stones:
            heapq.heappush(heap,-i)
        while(len(heap)>=2):
            x = heapq.heappop(heap)
            y = heapq.heappop(heap)
            heapq.heappush(heap,min((x-y),(y-x)))
            print(heap)
        return max(0,abs(heapq.heappop(heap)))

# 3 7 2
# -3 -7 -2
# -7-(-3), -3-(-7)
# -4, 4
