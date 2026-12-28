class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        ans=0
        stack=[]
        n=len(heights)
        for i in range(n+1):
            curr=0 if i==n else heights[i]
            while stack and heights[stack[-1]]>curr:
                h=heights[stack.pop()]
                w=i if not stack else i-stack[-1]-1
                ans=max(ans,h*w)
            stack.append(i)
        return ans
        