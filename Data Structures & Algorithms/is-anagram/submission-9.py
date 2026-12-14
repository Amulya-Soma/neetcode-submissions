class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicty = {}
        if(len(s)!=len(t)):
            return False
        for i in range(len(s)):
            dicty[s[i]] = dicty.get(s[i],0)+1
        for i in range(len(t)):
            dicty[t[i]] = dicty.get(t[i],0)-1
            if(dicty[t[i]]==0):
                del dicty[t[i]]
        return (len(dicty)==0)
