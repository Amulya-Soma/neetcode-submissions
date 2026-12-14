class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicty = {}
        heap = []
        for val in nums:
            dicty[val] = dicty.get(val,0)+1
        for i in dicty.keys():
            heapq.heappush(heap,(dicty[i],i))
            if(len(heap)>k):
                heapq.heappop(heap)
        res = []
        for _ in range(k):
            freq,ele = heapq.heappop(heap)
            res.append(ele)
        return res