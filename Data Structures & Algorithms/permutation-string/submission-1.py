class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2): return False
        n=len(s1)
        freq=[0]*26
        window=[0]*26
        for i in s1:
            freq[ord(i)-ord('a')]+=1
        for i in range(n):
            window[ord(s2[i])-ord('a')]+=1
        for i in range(len(s2)-n):
            if freq==window: return True
            window[ord(s2[i])-ord('a')]-=1
            window[ord(s2[i+n])-ord('a')]+=1
        return freq==window

        