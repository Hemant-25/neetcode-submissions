class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts1=[0]*26
        for c in s1:
            counts1[ord(c)-ord('a')]+=1
        counts2=[0]*26
        for c in s2[0:len(s1)]:
            counts2[ord(c)-ord('a')]+=1
        if counts1==counts2:
            return True
        l=0
        r=len(s1)
        while r<len(s2):
            counts2[ord(s2[l])-ord('a')]-=1
            counts2[ord(s2[r])-ord('a')]+=1
            if counts2==counts1:
                return True
            l+=1
            r+=1
        return False


        

        