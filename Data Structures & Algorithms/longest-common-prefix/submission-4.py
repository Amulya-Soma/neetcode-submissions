class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ShortestString = len(min(strs))
        res = ""
        for ch in range(ShortestString):
            ref = strs[0][ch]
            for i in range(len(strs)):
                if(strs[i][ch]!=ref):
                    return res
            res+=ref
        return res