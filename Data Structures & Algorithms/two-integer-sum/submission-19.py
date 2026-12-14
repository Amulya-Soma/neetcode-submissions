class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dicty = {}
        for i in range(len(nums)):
            val = target-nums[i]
            if val in dicty:
                return [dicty[val],i]
            dicty[nums[i]] = i
        print(dicty)