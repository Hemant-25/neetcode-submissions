class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        answer=[1]*n
        premap= sufmap=1
        for i in range(n):
            answer[i]=premap
            premap*=nums[i]
        for i in range(len(nums)-1,-1,-1):
            answer[i]*=sufmap
            sufmap*=nums[i]
        return answer

        

        