class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        l=0
        ans=0
        for i,char in enumerate(s):
            if char in seen and seen[char]>=l:
                l=seen[char]+1
            seen[char]=i
            ans=max(ans,i-l+1)
        return ans

        