class Solution:
    def trap(self, height: List[int]) -> int:
        l,r=0,len(height)-1
        maxl=height[l]
        maxr=height[r]
        ans=0
        while l<r:
            if maxl<maxr:
                l+=1
                maxl=max(maxl,height[l])
                ans+=abs(maxl-height[l])
            else:
                r-=1
                maxr=max(maxr, height[r])
                ans+=abs(maxr-height[r])
        return ans



        