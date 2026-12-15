class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest_length = len(min(strs))
        res = ""
        for ch in range(0,shortest_length):
            reference = strs[0][ch]
            for st in range(0,len(strs)):
                if(reference != (strs[st][ch])):
                    return res
            res+=reference
        return res
            