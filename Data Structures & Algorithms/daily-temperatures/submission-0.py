class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n=len(temperatures)
        stack=[]
        res=[0]*n
        for i,temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]]<temp:
                prev=stack.pop()
                res[prev]=i-prev
            stack.append(i)
        return res



        