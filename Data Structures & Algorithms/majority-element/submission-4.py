class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dicty = {}
        for i in nums:
            dicty[i] = dicty.get(i,0)+1
        for j in dicty.keys():
            if dicty[j]>(len(nums)//2):
                return j