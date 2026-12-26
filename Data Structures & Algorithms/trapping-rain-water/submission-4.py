class Solution:
    def trap(self, height: List[int]) -> int:
        ans=0
        l,r=0,len(height)-1
        maxl, maxr=height[l],height[r]
        
        while l<r:
            if maxl<maxr:
                l+=1
                maxl=max(maxl,height[l])
                ans+=(maxl-height[l])
            else:
                r-=1
                maxr=max(maxr, height[r])
                ans+=(maxr-height[r])
        return ans



        