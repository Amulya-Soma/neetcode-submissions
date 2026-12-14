class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dicty = {}
        for i in nums:
            dicty[i] = dicty.get(i,0)+1
            if(dicty[i]>1):
                return True
        return False